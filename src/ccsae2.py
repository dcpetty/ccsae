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
# - There is one row per area.
# - For each id there is an image named f"{image_base}-{id}{image_ext}".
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
#     alt="increasing co2 in the atmosphere"
#     onmouseover="light('a')" onmouseout="dark()" />
# - Add an <img> element after the <map> element:
#   <img id="ccsae" style="display: block; margin: auto; background-color: gold;"
#     usemap="#ccsae-map" src="https://dcpetty.dev/ccsae/images/v2/fseicdace.png"
#     alt="ccsae" />
# - Add a <script> element after the <img> element:
#   <script>
#     const uri = `https://dcpetty.dev/ccsae/images/v2/fseicdace`, ext = `.png`;
#     const img = document.querySelector(`img#ccsae`);
#     // console.log(img);
#     function light(id) { img.src = `${uri}-${id}${ext}`; }
#     function dark() { img.src = `${uri}${ext}`; }
#   </script>
#   The <script> element includes two functions: light(id) and dark(). These are
#   triggered by the onmouseover and onmouseout <area> events. They change the src
#   <img> property to images that reflect the mouse position associated with the area.
# - Write the completed <div> to output_path.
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
img_dir = 'https://dcpetty.dev/ccsae/images/v2/'    # base URI of images
img_base = op.join(img_dir, 'fseicdace')            # base URI of images
img_ext = '.png'                                    # URI image extension
csv_path = '../data/ccsae-v2.csv'                   # input path for .CSV
output_path = '../ccsae-v2.html'                    # output path for .HTML

# The coordinate columns, in the order that the coords attribute requires.
COORDS = ('ulx', 'uly', 'lrx', 'lry')

# HTML template for one <area> element.
AREA_TEMPLATE = """\
  <area shape="rect" coords="{coords}" href="{href}" alt="{alt}"
    onmouseover="light('{id}')" onmouseout="dark()" />"""

# HTML template for the whole document.
DOC_TEMPLATE = """\
<!-- https://dcpetty.dev/ccsae/ v{ver} -->
<div>
<map name="ccsae-map">
{areas}
</map>
<img id="ccsae" style="display: block; margin: auto; background-color: {color};"
  usemap="#ccsae-map" src="{uri}{ext}" alt="ccsae" />
<script>
  const uri = `{uri}`, ext = `{ext}`;
  const img = document.querySelector(`img#ccsae`);
  // console.log(img);
  function light(id) {{ img.src = `${{uri}}-${{id}}${{ext}}`; }}
  function dark() {{ img.src = `${{uri}}${{ext}}`; }}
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
    coordinates converted to int. Raise ValueError, naming the row, if a
    coordinate is missing or is not an integer, or if the corners of a rectangle
    are out of order."""
    # utf-8-sig skips the byte-order mark that some spreadsheets add.
    with open(path, newline='', encoding='utf-8-sig') as f:
        rows = []
        for record in csv.DictReader(f):
            row = {k: (record[k] or '').strip()
                   for k in ('id', 'uri', 'alt') + COORDS}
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
    to at least three digits, alt text is lowercased, and attribute values are
    escaped for HTML."""
    return AREA_TEMPLATE.format(
        coords=','.join(f"{row[c]:03d}" for c in COORDS),
        href=escape(row['uri']),
        alt=escape(row['alt'].lower()),
        id=escape(row['id']),
    )


def document(rows):
    """Return the complete <div> for the list of rows."""
    return DOC_TEMPLATE.format(
        ver=VER,
        areas='\n'.join(area_element(row) for row in rows),
        color=COLOR,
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