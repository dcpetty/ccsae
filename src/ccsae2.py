#!/usr/bin/env python3
#
# ccsae2.py
#
# CCSAE map on https://sites.google.com/view/coastal-climate-science/explainers.
#
# Assumptions:
# - csv_path names a comma-separated file whose first line is a header, with at
#   least these columns:
#     id        image-map area identifier, used in image names (a, b, ...)
#     ulx, uly  upper left (x, y) of the area rectangle
#     lrx, lry  lower right (x, y) of the area rectangle
#     uri       link for the area
#     alt       text describing the link
# - There is one row per area. Each id is a single character, and no two rows
#   have the same id.
# - Coordinates are pixels of the image at its full (natural) size.
# - There is an image named f"{img_base}{img_ext}", and for each id an image of
#   the same size named f"{img_base}-{id}{img_ext}".
#
# Function:
# - Read and check the rows of csv_path. The .CSV file is never written.
# - Create a <div> element with other elements, including a <map> element:
#   <div>
#     <map name="ccsae-map">
#       <!-- ... -->
#     </map>
#     <!-- ... -->
#   </div>
# - Create one <area> element within the <map> element per row, for example:
#   <area shape="rect" coords="135,010,510,060"
#     href="https://sites.google.com/view/coastal-climate-science/explainers/increasing-co2"
#     alt="Increasing CO2 in the atmosphere"
#     onmouseover="light('a')" onmouseout="dark()" onfocus="light('a')" onblur="dark()" />
# - Add an <img> element after the <map> element:
#   <img id="ccsae" usemap="#ccsae-map" alt="Coastal Climate Science / Activities and Experiments"
#     style="display: block; margin: auto; max-width: 100%; height: auto; background-color: lightcoral;"
#     src="https://dcpetty.dev/ccsae/images/v2/fseicdace.png" />
#   The image shrinks to fit a container narrower than it is, keeping its
#   proportions, but is never enlarged.
# - Add a <script> element after the <img> element, which:
#   - Defines uri and ext (the parts of the image URIs) and finds the <img>.
#   - Defines light(id) and dark(), which set the <img> src to the image for an
#     area or back to the plain image. The onmouseover and onmouseout <area>
#     events call them for mouse users, and onfocus and onblur for keyboard
#     users.
#   - Preloads the image for each id, so that the first hover over an area does
#     not wait for a download.
#   - Saves the original <area> coords and defines rescale(), which scales them
#     by the ratio of the displayed width of the <img> to its natural width, as
#     a browser does not do so itself. It does nothing while either is zero.
#   - Calls rescale() when the displayed size of the <img> changes (using a
#     ResizeObserver) and when an image loads.
# - Print the completed <div> and write it to output_path.
#
# Templates:
# - There are two, each filled in exactly once with str.format:
#     AREA_TEMPLATE  one <area> element, filled in once per row
#     DOC_TEMPLATE   the whole <div>, including the <map> tags, filled in once
#   No template produces another template. Because str.format treats { and } as
#   field markers, the literal braces of the JavaScript are doubled ({{ and }}).
#

import csv
import os.path as op
from html import escape

# Constant parameters.
# COLOR     show-through color for transparent .PNG files
# VER       CCSAE explainer image version
COLOR, VER = 'lightcoral', '0.6'
img_dir = 'https://dcpetty.dev/ccsae/images/v2/'    # URI of image directory
img_base = img_dir + 'fseicdace'                    # base URI of images
img_ext = '.png'                                    # URI image extension
csv_path = '../data/ccsae-v2.csv'                   # input path for .CSV
output_path = '../ccsae-v2.html'                    # output path for .HTML

# The coordinate columns, in the order that the coords attribute requires.
COORDS = ('ulx', 'uly', 'lrx', 'lry')

# HTML template for one <area> element.
AREA_TEMPLATE = """\
  <area shape="rect" coords="{coords}"
    href="{href}"
    alt="{alt}"
    onmouseover="light('{id}')" onmouseout="dark()" onfocus="light('{id}')" onblur="dark()" />"""

# HTML template for the whole document.
DOC_TEMPLATE = """\
<!-- https://dcpetty.dev/ccsae/ v{ver} -->
<div>
<map name="ccsae-map">
{areas}
</map>
<img id="ccsae" usemap="#ccsae-map" alt="Coastal Climate Science / Activities and Experiments"
  style="display: block; margin: auto; max-width: 100%; height: auto; background-color: {color};"
  src="{uri}{ext}" />
<script>
  const uri = `{uri}`, ext = `{ext}`;
  const img = document.querySelector(`img#ccsae`);
  // console.log(img);
  function light(id) {{ img.src = `${{uri}}-${{id}}${{ext}}`; }}
  function dark() {{ img.src = `${{uri}}${{ext}}`; }}

  // Preload the hover images.
  [...`{ids}`].forEach(id => {{ new Image().src = `${{uri}}-${{id}}${{ext}}`; }});

  // Scale the area coords to match the displayed size of the image.
  const areas = document.querySelectorAll(`map[name="ccsae-map"] area`);
  const original = Array.from(areas, a => a.coords.split(`,`).map(Number));
  function rescale() {{
    if (!img.clientWidth || !img.naturalWidth) return;  // not yet shown
    const scale = img.clientWidth / img.naturalWidth;
    areas.forEach((a, i) =>
      a.coords = original[i].map(n => Math.round(n * scale)).join(`,`));
  }}
  new ResizeObserver(rescale).observe(img);
  img.addEventListener(`load`, rescale);
</script>
</div>
"""


def resolve(path):
    """Return path, taken relative to the directory of this script, as a real
    path, so that the script can be run from any working directory."""
    return op.realpath(op.join(op.dirname(op.realpath(__file__)), path))


def read_rows(path):
    """Return the rows of the .CSV file at path as a list of dictionaries keyed
    by column name, with surrounding whitespace removed from every value and the
    coordinates converted to int. Raise ValueError, naming the row, if its id
    repeats an earlier one, if a coordinate is missing or is not an integer, or
    if the corners of a rectangle are out of order."""
    # utf-8-sig skips the byte-order mark that some spreadsheets add.
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = []
        for record in csv.DictReader(f):
            row = {k: (record[k] or '').strip()
                   for k in ('id', 'uri', 'alt') + COORDS}
            if any(row['id'] == other['id'] for other in rows):
                raise ValueError(f"row '{row['id']}': duplicate id in {path}")
            try:
                for c in COORDS:
                    row[c] = int(row[c])
            except ValueError:
                raise ValueError(f"row '{row['id']}': bad coordinate in {path}")
            if not (row['ulx'] < row['lrx'] and row['uly'] < row['lry']):
                raise ValueError(f"row '{row['id']}': corners out of order")
            rows.append(row)
    return rows


def area_element(row):
    """Return the <area> element for one row. Coordinates are padded with zeros
    to at least three digits, and attribute values are escaped for HTML."""
    return AREA_TEMPLATE.format(
        coords=','.join(f"{row[c]:03d}" for c in COORDS),
        href=escape(row['uri']),
        alt=escape(row['alt']),
        id=escape(row['id']),
    )


def document(rows):
    """Return the complete <div> for the list of rows."""
    return DOC_TEMPLATE.format(
        ver=VER,
        areas='\n'.join(area_element(row) for row in rows),
        color=COLOR,
        ids=''.join(row['id'] for row in rows),
        uri=img_base,
        ext=img_ext,
    )


def main():
    """Read the .CSV file and write the .HTML file."""
    # Build the whole document first, so that a bad .CSV file leaves any
    # existing .HTML file untouched.
    html_doc = document(read_rows(resolve(csv_path)))
    print(html_doc)
    path = resolve(output_path)
    with open(path, 'w', encoding='utf-8') as f:
        print(f"Writing {path}...")
        f.write(html_doc)


if __name__ == '__main__':
    main()
