# ccsae

Files for generating HTML ([v1](./ccsae.html) &amp; [v2](./ccsae-v2.html)) to go with [*Coastal Climate Science &mdash; Activities and Experiments*](https://sites.google.com/view/coastal-climate-science) (CCSAE) [explainers](https://sites.google.com/view/coastal-climate-science/explainers).

## Version 0.7

CCSAE is now the [Coastal Climate Change Toolkit](https://coastal-climate.mit.edu/) (CCCT). Versions 0.1–0.6 are kept as history under the old name.

- Explainer links now point to `coastal-climate.mit.edu`
- Files are renamed from `ccsae` to `ccct`
- The repository moved from [ccsae](https://github.com/dcpetty/ccsae) to [ccct](https://github.com/dcpetty/ccct)

## Version 0.6

The sixth version is a *complete rewrite* of everything, starting with a different base image ([v1](https://dcpetty.dev/ccsae/images/fseicdace.png) vs. [v2](https://dcpetty.dev/ccsae/images/v2/fseicdace.png)). The changes are:

- **Areas:** the "Less dissolved oxygen in water" explainer is no longer linked and the other explainers are re-lettered `a`–`o`; all have new coordinates (see [diagram](https://github.com/dcpetty/ccsae/blob/main/data/ccsae-v2.pdf)); an area `p` (lower left) links to the [source page](https://dcpetty.dev/ccsae/)
- **Images:** new hover images in `images/v2/`, on a `lightcoral` background instead of `gold`
- **Data:** coordinates, links and alt text are read from `data/ccsae-v2.csv` instead of being hard-coded in the script
- **Script:** `src/ccsae2.py` generates `ccsae-v2.html` using two simple templates, and checks the CSV for bad coordinates and duplicate IDs
- **Accessibility:** areas highlight on keyboard focus, alt text keeps its capitalization and the image has a descriptive `alt`
- **Responsive:** the image shrinks to fit narrow pages and the area coordinates scale with it
- **Performance:** hover images are preloaded
- **Copying images:** `src/copy.py` now has a `main(ver)` function and a list of v2 files

## Version 0.5

The fifth version of [https://dcpetty.dev/ccsae/ccsae.html](https://dcpetty.dev/ccsae/ccsae.html) using an `<img>` [`<map>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/map) was updated to include images that reflect the latest from [https://sites.google.com/view/coastal-climate-science/](https://sites.google.com/view/coastal-climate-science/) and that now include *16* explainers.

## Version 0.4

In order to allow for easier adjustments to the diagram, version 0.4 is a [p5.js](https://p5js.org/) sketch available at [https://dcpetty.dev/p5js/ccsae/](https://dcpetty.dev/p5js/ccsae/) (in the [p5js](https://github.com/dcpetty/p5js/) repo) based on this [map](https://drive.google.com/file/d/1FprjDBazKrCQTaQn9zqDLBZvqCTdRRNK/) and this [sheet](https://docs.google.com/spreadsheets/d/1rNqqxYPTbS7i4eP5O07fCUB0CsrdaG4itB4KsOd3UGo/) and editable on this [sketch](https://editor.p5js.org/dcpetty/sketches/x1MXpMMEI).

This is a <span style="font-variant: small-caps;">`Draft`</span>, with more work needed. The original approach using an `<img>` [`<map>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/map) is still extant.

## Version 0.3

In the third version, the files with `740x850` in the filenames seem to have trouble being served to browsers with [AdBlockPlus](https://adblockplus.org/) &mdash; [apparently](https://stackoverflow.com/questions/17255493/how-to-stop-adblock-plus-blocking-images-in-html-page) certain (image) files with image sizes in the filenames are blocked.

*However*, that was not *my* problem&hellip; in my case, using [Arc](https://arc.net/) with [uBlock Origin](https://ublockorigin.com/), I had to whitelist [`sites.google.com`](https://sites.google.com/) to get the embedded `<div>` to load.

*Therefore*, I added back in `*740x850.png` to [`images`](https://github.com/dcpetty/ccsae/tree/main/images) so there are now *two* copies of each `.PNG` file with different filenames.

## Version 0.2

As a secondary process:

- Add some [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript) functions for `onmouseover` and `onmouseout` that swap the images in and out for 14 [images](https://github.com/dcpetty/ccsae/tree/main/images) that have the additional letters *'a'* &ndash; *'n'* in their filenames &mdash; each of which has a transparent background for one of the *buttons*, so the `<img>` background color can show through.

## Version 0.1

The process of developing this `<div>` is as follows:

- Start with an [original image](./images/fseicdace-original.png) with 14 *buttons* and a list of 14 corresponding *URIs* (with their corresponding descriptions).
- After [Photoshop](https://www.adobe.com/products/photoshop.html)ping the [image](./images/fseicdace-740x850.png) to a 740 &#215; 850 format, make a [map](https://drive.google.com/file/d/1FprjDBazKrCQTaQn9zqDLBZvqCTdRRNK/) of coordinates of 14 *rectangles* corresponding to the 14 *buttons*.
- Write a [Python](https://docs.python.org/3/) [script](https://github.com/dcpetty/ccsae/blob/main/src/ccsae.py) to parse / compose the inputs and create the `<img>` [`<map>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/map) and 14 [`<area>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/area) elements where the *buttons* link to the *URIs*.

## Code

The generated `<div>` suitable for embedding in a [Google site](https://sites.google.com/) can be found in raw form [here](https://raw.githubusercontent.com/dcpetty/ccsae/refs/heads/main/ccsae-v2.html) and is shown below:

```html
<!-- https://dcpetty.dev/ccsae/ v0.6 -->
<div>
<map name="ccsae-map">
  <area shape="rect" coords="135,010,510,060"
    href="https://sites.google.com/view/coastal-climate-science/explainers/increasing-co2"
    alt="Increasing CO2 in the atmosphere"
    onmouseover="light('a')" onmouseout="dark()" onfocus="light('a')" onblur="dark()" />
  <area shape="rect" coords="325,105,375,190"
    href="https://sites.google.com/view/coastal-climate-science/explainers/warmer-air"
    alt="Warmer air and the greenhouse effect"
    onmouseover="light('b')" onmouseout="dark()" onfocus="light('b')" onblur="dark()" />
  <area shape="rect" coords="035,410,185,460"
    href="https://sites.google.com/view/coastal-climate-science/explainers/ocean-acidification"
    alt="Ocean acidification"
    onmouseover="light('c')" onmouseout="dark()" onfocus="light('c')" onblur="dark()" />
  <area shape="rect" coords="185,205,240,295"
    href="https://sites.google.com/view/coastal-climate-science/explainers/warmer-ocean"
    alt="Warmer ocean water"
    onmouseover="light('d')" onmouseout="dark()" onfocus="light('d')" onblur="dark()" />
  <area shape="rect" coords="325,235,375,320"
    href="https://sites.google.com/view/coastal-climate-science/explainers/more-water-vapor"
    alt="More water vapor in the air"
    onmouseover="light('e')" onmouseout="dark()" onfocus="light('e')" onblur="dark()" />
  <area shape="rect" coords="445,235,495,340"
    href="https://sites.google.com/view/coastal-climate-science/explainers/melting-glaciers"
    alt="Melting glaciers and ice sheets"
    onmouseover="light('f')" onmouseout="dark()" onfocus="light('f')" onblur="dark()" />
  <area shape="rect" coords="530,370,580,475"
    href="https://sites.google.com/view/coastal-climate-science/explainers/water-salinity"
    alt="Regional changes in water salinity"
    onmouseover="light('g')" onmouseout="dark()" onfocus="light('g')" onblur="dark()" />
  <area shape="rect" coords="325,400,375,510"
    href="https://sites.google.com/view/coastal-climate-science/explainers/More-clouds"
    alt="More clouds and turbulence"
    onmouseover="light('h')" onmouseout="dark()" onfocus="light('h')" onblur="dark()" />
  <area shape="rect" coords="145,510,290,555"
    href="https://sites.google.com/view/coastal-climate-science/explainers/sea-level"
    alt="Rising sea level"
    onmouseover="light('i')" onmouseout="dark()" onfocus="light('i')" onblur="dark()" />
  <area shape="rect" coords="445,445,495,560"
    href="https://sites.google.com/view/coastal-climate-science/explainers/water-density"
    alt="Changes in water density"
    onmouseover="light('j')" onmouseout="dark()" onfocus="light('j')" onblur="dark()" />
  <area shape="rect" coords="080,625,240,675"
    href="https://sites.google.com/view/coastal-climate-science/explainers/algal-blooms"
    alt="Harmful algal blooms (HABs)"
    onmouseover="light('k')" onmouseout="dark()" onfocus="light('k')" onblur="dark()" />
  <area shape="rect" coords="270,565,435,610"
    href="https://sites.google.com/view/coastal-climate-science/explainers/extreme-weather"
    alt="Extreme and changing weather"
    onmouseover="light('l')" onmouseout="dark()" onfocus="light('l')" onblur="dark()" />
  <area shape="rect" coords="450,625,620,670"
    href="https://sites.google.com/view/coastal-climate-science/explainers/ocean-circulation"
    alt="Changes to Atlantic Ocean circulation"
    onmouseover="light('m')" onmouseout="dark()" onfocus="light('m')" onblur="dark()" />
  <area shape="rect" coords="050,750,315,795"
    href="https://sites.google.com/view/coastal-climate-science/explainers/harm-to-marine"
    alt="Harm to marine life"
    onmouseover="light('n')" onmouseout="dark()" onfocus="light('n')" onblur="dark()" />
  <area shape="rect" coords="365,785,630,830"
    href="https://sites.google.com/view/coastal-climate-science/explainers/harm-to-human"
    alt="Harm to human and terrestrial life"
    onmouseover="light('o')" onmouseout="dark()" onfocus="light('o')" onblur="dark()" />
  <area shape="rect" coords="010,800,210,840"
    href="https://dcpetty.dev/ccsae/"
    alt="Source repository for code and images"
    onmouseover="light('p')" onmouseout="dark()" onfocus="light('p')" onblur="dark()" />
</map>
<img id="ccsae" usemap="#ccsae-map" alt="Coastal Climate Science / Activities and Experiments"
  style="display: block; margin: auto; max-width: 100%; height: auto; background-color: lightcoral;"
  src="https://dcpetty.dev/ccsae/images/v2/fseicdace.png" />
<script>
  const uri = `https://dcpetty.dev/ccsae/images/v2/fseicdace`, ext = `.png`;
  const img = document.querySelector(`img#ccsae`);
  // console.log(img);
  function light(id) { img.src = `${uri}-${id}${ext}`; }
  function dark() { img.src = `${uri}${ext}`; }

  // Preload the hover images.
  [...`abcdefghijklmnop`].forEach(id => { new Image().src = `${uri}-${id}${ext}`; });

  // Scale the area coords to match the displayed size of the image.
  const areas = document.querySelectorAll(`map[name="ccsae-map"] area`);
  const original = Array.from(areas, a => a.coords.split(`,`).map(Number));
  function rescale() {
    if (!img.clientWidth || !img.naturalWidth) return;  // not yet shown
    const scale = img.clientWidth / img.naturalWidth;
    areas.forEach((a, i) =>
      a.coords = original[i].map(n => Math.round(n * scale)).join(`,`));
  }
  new ResizeObserver(rescale).observe(img);
  img.addEventListener(`load`, rescale);
</script>
</div>
```

<hr>

[&#128279; permalink](https://dcpetty.github.io/ccsae/) and [&#128297; repository](https://github.com/dcpetty/ccsae/) for this page.
