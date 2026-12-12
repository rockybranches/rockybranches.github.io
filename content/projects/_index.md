---
title: Projects
description: "Open source projects from Rocky Branches: road-distance market analysis, a drill-hole data pipeline, shared data visualization and GIS tooling."
---

Open source projects from Rocky Branches.

This site and the project web apps share one brand kit, rb-brand: the same logo, colors, icons, and layout patterns, defined in one place and inherited everywhere else. The rb-road-network map page and the rb-rimrock site carry the same mark and colors as this site, and rb-viz uses the brand's neutral colors for chart grid lines and annotations.

## rb-road-network

**rb-road-network** produces market area reports by road distance. Give it a start point and a distance by road: it finds the area that can be reached within that distance, lists the U.S. counties the area touches, and reports their population from 2010 to 2030 with the tons of material that population implies.

The analysis runs as a Python Worker on Cloudflare, reading its road, county, and population data from a D1 database. It replaced the project's earlier C++ program in November 2026. There are two ways to use it:

- **The map page**, served by the Worker at [roads.rockybranches.com](https://roads.rockybranches.com): click a start point, run, and see the reachable area and the county table.
- **The command-line client**, which sends the same requests and saves the report files.

### A worked example

![The rb-road-network map page after a 75 km run from Atlanta: the form and six summary figures on the left, and on the right a map with the reachable area shaded in five bands of road distance inside a dashed circle.](/images/projects/rb-road-network/map-page-atlanta.jpg)

*A 75 km run from a start point in Atlanta, on the live map page.*

This run reaches 11,669 km² in 33 Georgia counties. Their population rises from 6,009,626 in 2015 to 7,293,923 in 2030, an increase of 21.4%, and at 4.5 tons per person the 2030 population implies 32,822,654 tons of material.

The shaded area is what can be reached by road, in bands of 15 km. The dashed circle is the same 75 km in a straight line, so the gap between the two shows how much less ground the roads cover than a radius on a map suggests. One of the 33 counties, Pickens, is touched by only 0.2 km² of reachable area: the option to leave out barely touched counties is for cases like this.

### How it works

Roads and county boundaries are stored on one national grid of 250 m cells. The roads are OpenStreetMap data for the whole contiguous United States, from the November 2026 Geofabrik state extracts.

A request loads the grid tiles around the start point. If the point is not on a road, it is moved to the nearest road cell, up to 2 km away. A shortest-path search then runs across road cells and keeps every cell within the distance budget: 75 km by default, and anywhere from 1 km to 300 km. The same input always gives the same answer. The earlier program traced random walks along the roads, so two runs could reach different counties.

A county is included when the reachable area touches it; an option leaves out counties with less reachable area than a given figure. The report sums the included counties' population for 2010, 2015, 2020, 2025, and 2030, then derives the increase from 2015 to 2030 and the tons of material at a set rate per person (4.5 by default). These are whole-county totals, not population clipped to the reachable part of each county. Counties without a figure for every year are listed separately rather than dropped.

### The map page

The page has a form and results on the left and the map on the right. Under its title it names the road and county datasets it is reading.

- **Analyze:** set the start point by clicking the map or typing coordinates, give the run an optional name, and set the road distance (75 km by default) and the tons per person (4.5 by default). Under "More options", a minimum reachable area leaves out counties that are barely touched.
- **Results:** six figures sum up the run: the number of counties, the population in 2015 and in 2030, the growth between them, the tons needed in 2030, and the reachable area. Below them, a table lists every county with its population for 2010, 2015, 2020, 2025, and 2030 and its reachable area in km², with a total row.
- **Map:** the reachable area is drawn in five bands of road distance, with a legend, a label on the start point, a dashed circle at the same distance in a straight line, and a button that zooms to the area.
- **Downloads:** the population table in LaTeX, the reachable area as GeoJSON, and the map as a PNG image. A fully detailed GeoJSON, with every reached 250 m cell, is built in the background and offered when it is ready.
- **Saved:** every analysis is stored and listed with its name or coordinates, date, distance, county count, and population. Each has a link that opens it again.
- **Batches:** upload a CSV with `site`, `lat`, and `lon` columns, up to 500 sites, with an optional batch name and the same distance and tons settings. Sites run one at a time, so a batch can be stopped and resumed, and it ends with a summary CSV of one line per site.

### Command-line client

```shell
rb-road-network status
rb-road-network run --lat 33.732 --lon -84.4166 --name Atlanta
rb-road-network batch --csv batch_inputs.csv
```

`run` prints the county table and saves the LaTeX table, the full result as JSON, and the reachable area as GeoJSON. `batch` does the same for every site in a CSV, and an interrupted batch continues with `--resume`.

### Example maps

These two maps come from the earlier C++ program. The Worker reports the same kind of county coverage, drawn on the map page instead of as an image file.

![Example market area around Atlanta: included counties are highlighted in green, with surrounding county boundaries shown in gray.](/images/projects/rb-road-network/justPopResult.png)

*Atlanta-area county coverage from a sample run of the earlier program.*

![Road-network market-area output for the Pigeon Point sample site.](/images/projects/rb-road-network/PigeonPointResult.png)

*A second sample result from the earlier program, for another site.*

+ [Live site](https://roads.rockybranches.com)
+ [Source code](https://github.com/rockybranches/rb-road-network)

## rb-rimrock

A collaborative project supporting the Rimrock-Snowstorm mining project in Nevada, USA. **rb-rimrock** brings the records of the 2007 to 2008 exploration program at the Rimrock Prospect, in the Sheep Creek Range of Lander County, into one database and one web app: the lab certificates, the geologic logs, the core photos, the X-ray diffraction report, and the published paper. Every assay, log entry, and core-box photo is tied to its hole and depth, so a reader can go from a grade in a table to the rock it came from.

The site holds:

- **6 core holes** (5 angled, 1 vertical), with 8,281 feet of core (2,524 m)
- **1,623 assayed core intervals**, with 58,468 lab results on 16 ALS Chemex certificates
- **1,659 logged 5-foot intervals** from the geologic logs
- **1,134 photos and scans**, 994 of them core boxes
- **143 surface rock-chip samples** from 2007, and 8 X-ray diffraction samples

### The site

![The drill hole page for core hole R9: hole details and a lithology bar at the top, a strip log of lithology, gold, silver, arsenic, lead, and gold weight against depth on the left, and on the right the log entry and assay values for the interval at 573 feet.](/images/projects/rb-rimrock/drill-hole-r9.png)

*Core hole R9 with a depth selected: the strip log, and that interval's log entry and assay.*

- **Overview:** a map of the drill collars and hole traces on a USGS topographic base, with an optional overlay of the gold-weighted surface correlation; the holes in 3D, with each assayed interval colored and sized by its gold or silver grade; and a table of the highest-grade intervals, where a click opens the hole at that depth.
- **Drill holes:** one page for each hole. A strip log shows lithology, gold, silver, two elements of the reader's choice, and a gold co-enrichment weight against depth. Clicking a depth shows that interval's log entry, its full assay, and the photo of its core box. Below the log are every core-box photo from top to bottom, the elements that track gold in that hole, its lab certificates, and its X-ray diffraction samples.
- **Geochemistry:** a correlation matrix of the 36 analyzed elements, by rank or on log values, for all holes or one; a heatmap of which elements travel with gold, hole by hole; a cross-plot of any two elements with one hole highlighted; and a comparison of the core with the 2007 surface rock chips.
- **Mineralogy:** the X-ray diffraction results from the Nevada Bureau of Mines and Geology laboratory: the minerals found in each sample, the scans drawn so that up to three can be compared, and the original diffractograms.
- **Photos:** the archive of photos and scans, filtered by kind and by hole. Each core-box photo is tied to its depth interval and opens the hole there.
- **Library:** the documents behind the data: the 2010 Geological Society of Nevada paper by Capps, Noble, and Jorgensen, with its text and figures; a 2022 preliminary analysis of the surface geochemistry; the X-ray diffraction report; two downhole surveys; the core logging codes; and the list of ALS Chemex certificates.

The site has a light and a dark theme.

### How it is built

The web app is a Python Worker on Cloudflare, written with FastAPI, over a D1 database. The page, the photos, and the document pages are static files, so only the data API runs Python. Heavy results, such as the correlation matrices, are computed when the database is built, not on each request. The charts, maps, and page blocks come from rb-viz.

The same repository holds the `rimrock` command-line tool that builds all of it. It imports the per-hole drill logs and assays, correlates element concentrations against gold (Au), writes per-hole reports with bar charts, pie charts, and a map, builds the database from the raw archives, prepares the photos and document pages, and copies the database to D1.

The gold co-enrichment weight on the strip log is not a statistical correlation. For each sample, it multiplies each element's normalized value by gold's and sums the products, so it is high where an element and gold are both high.

+ [Project site](https://rb-rimrock.rockybranches.com)
+ [Source code](https://github.com/rockybranches/rb-rimrock)

## rb-viz

**rb-viz** is the shared data visualization library of the Rocky Branches projects: one set of colors, charts, maps, and page blocks, so that a strip log or a correlation matrix looks and behaves the same in rb-rimrock, rb-assay, rb-road-network, and in a notebook.

It has two halves that share one color definition:

- **JavaScript and CSS**, for web apps and generated dashboards. Charts are drawn with Plotly and maps with Leaflet.
- **Python** (`rb_viz`), for notebooks, reports, and static images, built on matplotlib with Plotly and folium as extras.

The components cover drill-hole strip logs, correlation and matrix heatmaps, ranked bars, cross-plots, histograms, 3D drill holes, and plan views; Leaflet layers for graded sample points, drill collars, and reachable areas in distance bands; and page blocks such as stat tiles, sortable tables, and an image lightbox.

### Walkthrough

The screenshots below are from the component gallery, which draws every component with made-up data. To run it from a checkout of rb-viz:

```shell
npm install
npm run gallery        # then open http://localhost:8765/examples/
```

**1. Draw a strip log.** Chart functions return a plain `{ data, layout, config }` object, and `draw()` puts it on the page. A strip log takes a list of tracks, each a set of depth intervals: categories for lithology, values for assays.

```html
<link rel="stylesheet" href="rb-viz.css">
<script src="https://cdn.jsdelivr.net/npm/plotly.js-dist-min@2.35.2/plotly.min.js"></script>
<div id="strip" class="plot" style="height:640px"></div>
<script type="module">
  import { draw, stripLog, onDepthPick, lithologyColor } from "./rb-viz.esm.js";

  draw("strip", stripLog([
    { type: "category", title: "Lithology", color: lithologyColor,
      intervals: [{ from: 0, to: 40, label: "Shale" }, { from: 40, to: 100, label: "Chert" }] },
    { type: "value", title: "Au (g/t)", name: "Au", log: true,
      intervals: [{ from: 0, to: 5, value: 0.02 }, { from: 5, to: 10, value: 1.4 }] },
  ], { depthTitle: "Depth (ft)" }));
  onDepthPick("strip", (depth) => console.log("picked", depth));
</script>
```

`onDepthPick` reports the depth a reader clicks, which the gallery uses to fill the detail card beside the log. `rankedBars` takes a mapping of names to values and sorts it.

![A strip log with a lithology column and four value tracks against depth, a selected depth marked in red, a card of element values for that depth, and a ranked bar chart of correlation with gold.](/images/projects/rb-viz/drill-hole.png)

*`stripLog` with a selected depth, and `rankedBars`.*

**2. Add the geochemistry charts.** Every chart is drawn the same way, so a page is mostly a list of `draw()` calls:

```js
draw("corr", correlationHeatmap({ labels, matrix }));
draw("cross", crossPlot(
  [{ name: "Other holes", points: others }, { name: "H1", points: mine }],
  { xTitle: "Ag g/t", yTitle: "Au g/t" }));
draw("hist", logHistogram(
  [{ name: "Other holes", values: otherAu }, { name: "H1", values: mineAu }],
  { title: "Au (g/t)", binSize: 0.15 }));
```

![A correlation heatmap of ten elements, a matrix heatmap of correlation with gold by hole, a cross-plot of gold against silver with one hole highlighted, a histogram of gold values, and two overlaid line scans.](/images/projects/rb-viz/geochemistry.png)

*`correlationHeatmap`, `matrixHeatmap`, `crossPlot`, `logHistogram`, and `lineOverlay`.*

**3. Switch themes.** The stylesheet holds the color tokens for light and dark. Charts read their colors when they are drawn, so draw them again after a switch:

```js
bindThemeToggle(button, { onChange: redraw });
```

![The same strip log, detail card, and ranked bar chart in the dark theme.](/images/projects/rb-viz/drill-hole-dark.png)

*The drill-hole components in the dark theme.*

**4. Use the same look from Python.** Figure functions take data and return a figure:

```python
import pandas as pd
from rb_viz import figures

fig = figures.ranked_bars(pd.Series({"As": 0.41, "Sb": 0.37, "Hg": 0.12}), xlabel="R² with Au", annotate_from=0.1)
fig.savefig("r2.png")
```

`rb_viz.web.standalone_page()` goes one step further and writes a dashboard as a single HTML file, with the JavaScript components and your data inlined.

+ [Source code](https://github.com/rockybranches/rb-viz)

## docker-qgis-postgis

Docker-based setup for QGIS and PostGIS, enabling reproducible geospatial analysis environments.

+ [Source code](https://github.com/rockybranches/docker-qgis-postgis)

## terrachem

3D terrain and geochemistry generator. Procedural world-building with simulated mineral distribution and erosion.

+ [Source code](https://github.com/rockybranches/terrachem)

---

All of our projects, forks, and contributions are on [GitHub](https://github.com/rockybranches).
