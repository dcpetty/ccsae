#!/usr/bin/env python3
#
# copy.py
#
# Copy CCSAE files from image_src dir to a fixed format in image_dest dir.
# main(ver) copies the files listed under data[ver].
#

import os.path as op
import shutil as su

# Framework showing the effects of increased carbon dioxide
# in the atmosphere on coastal environments
image_base = 'fseicdace'    # base filename of destination images
image_ext = '.png'          # destination image filename extension
version = 'v2'              # default data key

data = {
    'v1':  # V1 from 2025/06.
        [
            '../data/ccsae-explainer-graphics-v1/', # image source directory
            '../images/',                           # image destination directory
            # A list of 16 files in order.
            # - The 1st corresponds to f"{image_base}-a{ext}"
            # - The 2nd corresponds to f"{image_base}-b{ext}"
            # ...
            # - The 16th corresponds to f"{image_base}-p{ext}"
            [ l for l in """
1CO2.png
2warm-air.png
3acidification.png
4warmer-water.png
5water-vapor.png
6glaciers.png
7salinity.png
8clouds.png
9rising-sea.png
10density.png
11oxygen.png
12algal-bloom.png
13weather.png
14atlantic.png
15marine-life.png
16human-life.png
            """.split('\n') if l.strip() ],
        ],
    'v2':   # V2 from 2026/12.
        [
            '../data/ccsae-explainer-graphics-v2/', # image source directory
            '../images/v2/',                        # image destination directory
            # A list of 16 files in order.
            # - The 1st corresponds to f"{image_base}-a{ext}"
            # - The 2nd corresponds to f"{image_base}-b{ext}"
            # ...
            # - The 16th corresponds to f"{image_base}-p{ext}"
            [ l for l in """
a.png
b.png
c.png
d.png
e.png
f.png
g.png
h.png
i.png
j.png
l.png
m.png
n.png
o.png
p.png
q.png
            """.split('\n') if l.strip() ],
        ],
    }


def main(ver):
    """Copy the files listed in data[ver] from its source directory to its
    destination directory, renaming them in order to -a, -b, and so on."""
    image_src, image_dest, files = data[ver]
    # print(image_src, image_dest, files)

    # Copy the files accordingly
    src_dir = op.realpath(op.join(op.dirname(op.realpath(__file__)), image_src))
    dest_dir = op.realpath(op.join(op.dirname(op.realpath(__file__)), image_dest))
    # print(image_src, image_dest)

    for i, name in enumerate(files):
        from_path = op.join(src_dir, name)
        to_path = op.join(dest_dir, f"{image_base}-{chr(ord('a') + i)}{image_ext}")
        print(f"  {from_path}\n\u2192 {to_path}")
        su.copy(from_path, to_path)


if __name__ == '__main__':
    main(version)
