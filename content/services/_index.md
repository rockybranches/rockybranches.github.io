---
title: "Consulting services"
description: "I turn field data, legacy files and large time series into GIS packages, dashboards and data pipelines."
ShowToc: false
---

I'm **Robbie Capps, PhD**, a data scientist and software developer, and I consult through Rocky Branches, LLC. I bring more than two decades of geospatial fieldwork and analysis, and a PhD in computational neuroscience.

<img src="/images/robbie-capps.jpg" alt="Robbie Capps" width="160" height="160" style="border-radius:50%">

If you have scattered reports, legacy files, field data or a large time-series dataset that should be a map, a dashboard or a working pipeline, that is the work I do.

## What I can do for you

### Geospatial analysis and GIS packages
**For:** exploration and mining teams, quarry and aggregate developers, and consultants sitting on historic reports.
**You get:** a documented GIS package (QGIS, PostGIS, GDAL/OGR) that anyone on your team can open, plus site and market-area analyses measured by real road distance and joined to U.S. county population.

### Interactive dashboards and automated reports
**For:** project teams and stakeholders who need to explore data without writing code.
**You get:** a live dashboard and scripted PDF reports that rebuild themselves when your data changes.

### Data pipelines and ETL
**For:** teams with large, messy time series, sensor or health data.
**You get:** a tested, documented Python pipeline that runs on the cloud you already use (AWS, Databricks or Cloudflare) and turns raw records into features and reports.

### Scientific computing and modeling
**For:** research groups and startups that need a model built and put into production.
**You get:** statistical, predictive or dynamical-systems models fitted to your data and served behind an API (FastAPI) your software can call.

**Truly full stack:** I work at every layer, from low-level code and data pipelines to APIs, web apps and the infrastructure they run on. One person can carry your project from raw data to a deployed product that stays maintained.

## Selected work

### [Rimrock Prospect sample report](https://rb-rimrock.rockybranches.com)
An illustrative sample report, an example of what rb-assay produces: the records of the 2007–2008 Phase 1 exploration program at the Rimrock Prospect in the Sheep Creek Range, Lander County, Nevada, as one report you can explore.

- **The data:** 6 core holes, 8,281 feet of core, 1,623 assayed intervals and 58,468 lab results from 16 ALS certificates, plus 1,659 logged 5-foot intervals and 1,134 photos and scans.
- **What you can do:** see the collars and hole traces on a topographic map, view assays in 3D sized and coloured by grade, jump from a table of the highest-grade intervals straight to that depth in the hole, and browse geochemistry, XRD mineralogy, core-box photos and a report library.
- **How it's built:** a Python Worker on Cloudflare serves everything from a D1 database, with a public API.

### [Road-distance market analysis](https://roads.rockybranches.com)
Pick a start point and a distance by road, and the tool finds the area reachable within it, lists the U.S. counties that area touches and projects their population. I built it to evaluate quarry sites.

- **Inputs:** a point on the map or its coordinates, a road distance (75 km by default, anywhere from 1 to 300 km) and tons of material per person.
- **Outputs:** the reachable area drawn in five bands of road distance, a county table with population from 2010 to 2030 and the tons it implies, and downloads as a LaTeX table, GeoJSON and a PNG map. Every analysis is saved with a link to reopen it.
- **How it works:** OpenStreetMap roads for the contiguous United States on a national 250 m grid, searched by shortest path, so the same input always gives the same answer. It runs as a Python Worker on Cloudflare with a D1 database.

### Health data at scale (Teladoc Health)
As Data Scientist III, I built the end-to-end pipeline that processed about 28.8 million rows of continuous glucose monitor data for 10,000+ users and produced weekly, human-readable recommendations.

### [time2eat](https://time2eat.pfun.app)
A live web app that suggests when to eat based on how you feel today. You pick how you're feeling and, if you like, your usual meal times, and it returns a meal-timing suggestion drawn from precomputed simulations of a circadian and glucose model, with a chat panel for follow-up questions. I designed and built it end to end. It's for exploration, not medical advice.

### [Girth](https://girth.pfun.app)
A playful browser take on the classic Snake arcade game: eating berries makes you thicker instead of longer, while your girth drains over time and every turn costs extra. It has solo and versus modes, a leaderboard, and keyboard or swipe controls, with diagonals.

### [Circadian rhythm and blood glucose simulation engine](https://pfun-health.github.io/pfun-cma-model/)
An open-source physiological model of how cortisol, melatonin and adiponectin shape blood glucose across the day. It fits to real continuous glucose monitor data, compresses weeks of readings into a compact set of parameters, and ships as a Python package with a command-line tool and a FastAPI service.

### Patent and publications
A published patent on AI for automated health advisement, and peer-reviewed research. They're listed on my [Google Scholar profile](https://scholar.google.com/citations?user=onDk9qcAAAAJ&hl=en).

More about me at [robcapps.com](https://robcapps.com) and [PFun Digital Health](https://pfun.one).

## How I deliver

Behind every engagement is my own custom software factory: the tools and practices I've built to manage and maintain production-scale software projects. It keeps work moving across technical and interprofessional domains, for several stakeholders at once, on reproducible environments. The details stay in-house; what you see is the result.

## How to work with me

1. Send a short description of your problem, or a sample of your data.
2. Typically within 5 business days, I'll tell you what's feasible and how I'd approach it.
3. I propose a scope, billed hourly or as a fixed price for a first milestone, and you pick.
4. You get regular progress updates and documented deliverables you own.

**Rates:** hourly consulting from $100/hour. Fixed-price quotes for well-defined projects.
**Availability:** part-time, as needed, U.S. Pacific Time.

## Contact {#contact}

- **Email:** contact[at]rockybranches[dot]com
- **Book a 20-minute call:** [cal.com/robbie-capps](https://cal.com/robbie-capps/consulting-intro-call)
- **LinkedIn:** [linkedin.com/in/robbie-capps](https://linkedin.com/in/robbie-capps)
- **Upwork:** [Robbie C. on Upwork](https://www.upwork.com/freelancers/~019ba64d65d028cbc6)

Prefer GitHub? You can still [open an issue](https://github.com/rockybranches/rockybranches.github.io/issues) on this site's repository.
