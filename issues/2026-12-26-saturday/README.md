# Weekend Reads - Hydrology, AI, and Science: Saturday, December 26, 2026

47 min read

## New This Week

### 1. AI-assisted code changes make the SWAT+ river basin model faster
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539065933336629249 -->
<!-- type: tool -->

> **21%** average cut in SWAT+ run time from AI-assisted patches, per Google

**Google's Antigravity team reported that Gemini 4 helped speed up widely cited open-source simulation engines, including the river basin model SWAT+.** Six SWAT+ patches are merged and one is in review. The best workflow ran 30% faster. A SWAT+ developer quoted in the article says parallel code now runs a five-year simulation of the world in under 2 hours, down from more than 23.

That version drives CoSWAT, a global SWAT+ model at 1 km resolution. CoSWAT's first calibration pass, dated December 16, lists 1,126 gauges with a KGE of at least 0.50. The benchmarks are Google's own, and results vary with workload and hardware.

[Article](https://antigravity.google/blog/accelerating-simulation-engines-with-gemini/) · [CoSWAT](https://coswat.com/) · [WISE](https://wise.tamu.edu/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539065933336629249)

### 2. DocLatex converts Word manuscripts into journal LaTeX templates
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539155361203752960 -->
<!-- type: tool -->

**Vidhilekha Soft Solutions offers DocLatex, a web tool that moves a Word or LaTeX manuscript into a journal's LaTeX template.** You upload the file, tag the sections in the browser and convert. The company says this takes about five minutes and uses no AI in the conversion. Three templates are built in, and you can upload a .zip file for other journals. If a paper is rejected, the same file can be moved to the next journal's template.

Files still go to the company's server, where they are removed automatically after seven days, so check your co-authors' and funder's rules first. The tool runs on paid credits, with enough free ones at sign-up for a first paper.

[DocLatex](https://doclatex.com/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539155361203752960)

### 3. Hourly rainfall estimates improve by blending radar, satellite, reanalysis and terrain
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539699196715720704 -->
<!-- doi: 10.1029/2026wr044533 -->
<!-- type: paper -->

> **38.7%** higher mean KGE in central Texas than a satellite product with similar delay

**Fang Wang and Di Tian from Auburn University published a paper in *Water Resources Research* (2026) on estimating hourly rainfall with machine learning in places with few gauges.**

**Summary.** Gauges are sparse, mountains block radar, and gauge-corrected satellite products arrive months late. It was unclear whether one model could cope when a key source is missing, or move to a new region with few gauges. The authors built XTPrecip, a transformer model that learns from rain gauges how to combine radar, satellite, reanalysis and elevation data on a 4 km hourly grid. They trained it on 60 gauges in the Appalachians with data from 2002 to 2021, and tested 11 combinations of inputs. They then adapted it to the western US coast, central Texas and northeastern Brazil, using 20 local gauges in each region and testing on the rest.

**Findings.** In the Appalachians, the best version reached a median KGE above 0.65 at gauges kept out of training. Stage IV, the US gauge-corrected radar product, reached about 0.55. For heavy rain (10 mm/h or more), the median F1 score, which balances missed events against false alarms, exceeded 0.40. Most satellite and reanalysis products stayed below 0.15.

The gains carried over to the other regions:

- **Western US coast:** mean KGE was 0.55, against 0.48 for the NLDAS forcing data and −0.70 for Stage IV, which has serious radar artifacts there.
- **Near-real-time version:** this uses no radar and runs about 4 hours behind. It was compared with IMERG Early, a satellite product with a similar delay. Mean KGE rose from 0.31 to 0.43 in central Texas and from 0.16 to 0.30 in northeastern Brazil.

Radar still matters: removing it caused a substantial drop in skill. Adding hours after the target time barely helped, which is good news for real-time use.

**Caveat.** Some inputs already contain gauge data, so the authors cannot rule out indirect overlap with the test gauges. Snowfall was not evaluated separately. Heavy rain also remains hard to catch: on the western coast, median recall was only 0.12, meaning most heavy hours were missed.

![Box plots comparing XTPrecip with nine rainfall products on four skill scores, above a chart of how much each input contributes](figures/03-fig2.png)

*Figure 2 from Wang and Tian (2026). XTPrecip (red, far left in each panel) has the highest median on all four scores in the Appalachians. License: CC BY.*

![Line charts of skill against the number of local gauges used for adaptation in central Texas and northeastern Brazil](figures/03-fig7.png)

*Figure 7 from Wang and Tian (2026). Three gauges are enough to beat the satellite products in Texas, but in Brazil KGE passes both satellite benchmarks only with about 10. License: CC BY.*

[Paper](https://doi.org/10.1029/2026wr044533) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539699196715720704)

### 4. A profile of the analyst mapping US pumped storage potential
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539736348992245760 -->
<!-- type: news -->

**The National Laboratory of the Rockies published a profile of Evan Rosenlieb, a geospatial data scientist who maps where pumped storage hydropower could be built in the United States.** Pumped storage moves water uphill when electricity is plentiful and releases it through turbines when it is needed. The article says 41 plants now provide 82% of the country's utility-scale energy storage, but no new purpose-built plant has broken ground since the 1980s. Good sites need enough elevation and two reservoirs close together.

The rest is a career story. Rosenlieb considered studying jazz guitar, took a degree in economics, worked in soil ecology and then trained in planning and mapping. It may interest students who are unsure how a winding path leads to energy and water research.

[Article](https://www.nlr.gov/news/detail/program/2026/pumping-up-the-volume-on-pumped-storage-hydropower) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539736348992245760)

### 5. PyRegTools brings regularization methods for inverse problems to Python
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539655785899778050 -->
<!-- type: tool -->

**Eric Brandão released the first public version of PyRegTools, a Python package for discrete ill-posed inverse problems.** These are problems where you infer a cause from noisy measurements and small errors can ruin the answer. The package offers regularization methods, automatic choice of the regularization parameter, iterative solvers and convex optimization, for real or complex data.

Six worked notebooks cover a gravity survey, image deblurring, heat diffusion, a sound field, multi-exponential decay and computed tomography. That makes it useful for teaching as well as research. It installs with `pip install pyregtools` and carries an MIT license.

[Documentation](https://pyregtools.readthedocs.io/) · [Code](https://github.com/eric-brandao/pyregtools) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539655785899778050)

### 6. Slides on handling Zoom interviews for faculty jobs
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539641816564793344 -->
<!-- type: job -->

**Tianyin Xu shared slides on first-round Zoom interviews for faculty jobs, written for computer science PhD students and postdocs.** The advice draws on four years on a faculty search committee at the University of Illinois Urbana-Champaign and more than a hundred interviews.

These calls often last about 30 minutes. The slides suggest preparing for five topics: your research, your future plans, teaching, why this department, and your own questions. They also advise learning who will interview you, doing mock interviews, testing your internet connection, and behaving like a future colleague rather than a student. Most of it applies outside computer science.

[Slides](https://docs.google.com/presentation/d/1Cg53kcVzsG0a2dSvzqWT8w8-5BmQBp6EHsesQuKZt-I) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539641816564793344)

### 7. One fixed rating curve is often not enough
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539885280946925568 -->
<!-- doi: 10.22230/jwsm.2026v8n2a73 -->
<!-- type: paper -->

> **Almost 18%** of the Canadian gauges examined may have rating curves that loop during floods

**R. Dan Moore from the University of British Columbia and Paul H. Whitfield from the University of Saskatchewan published a review in *Confluence: Journal of Watershed Science and Management* (2026) on the hydraulics behind stage-discharge rating curves.**

**Summary.** Streamflow records commonly come from water level, converted to discharge with a rating curve. This review explains what shapes that curve, why it moves, and which tools can correct or extend it. Hydraulic theory for open channels is well established, but applying it to rating curves is still an active research area. The authors cover the governing equations, the causes of shifting curves, and the use of hydraulic models where measurements are few. They aim it especially at early-career hydrographers without a formal background in open-channel hydraulics.

**Findings.** Many curves need separate segments, because the feature controlling the water level changes as the river rises. Even in a stable channel, the relationship can shift:

- **Ice** adds friction, so the same discharge needs a higher stage. Winter gaugings plot above the open-water curve and scatter widely.
- **Plants** can add 0.05 to 0.10 to Manning's *n*, the roughness coefficient. Typical values for gravel-bed rivers are only 0.028 to 0.035.
- **Backwater** from tributaries, lakes, tides or beaver dams raises the stage. In one example, beaver activity led to shifts that exceeded 0.6 m within a single summer.
- **Passing floods** create a loop, called hysteresis: at the same discharge, the stage is lower while the river rises than while it falls. In an analysis of Water Survey of Canada gauges, almost 18% of the stations examined were potentially affected.

Hysteresis is most likely where the bed slope is low and the stage changes quickly. One guideline treats it as insignificant on bed slopes above 0.001. The Jones method can correct for it with a single stage recorder, while backwater generally calls for two.

Hydraulic models can extend a curve beyond the measured flows, with mixed results. In one test of the HEC-RAS model, mean errors were below 5%, but errors for individual gaugings ranged from about −70% to over 100%.

**Caveat.** The authors say the hysteresis corrections still need to be compared before hydrographers can be told which to use.

![Stage against discharge for the M'Clintock River, with ice-affected gaugings sitting above the open-water curve](figures/07-fig7.png)

*Figure 7 from Moore and Whitfield (2026). Open-water gaugings (red) follow one curve, while ice-affected gaugings (blue) sit above it and scatter. License: CC BY-NC-ND.*

![Sketch of a looped stage-discharge relationship during a flood, around the steady-flow curve](figures/07-fig9.png)

*Figure 9 from Moore and Whitfield (2026). The river follows the lower path as it rises and the upper path as it falls. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.22230/jwsm.2026v8n2a73) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539885280946925568)

### 8. miniwx trains a global weather model in under 15 minutes
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539804936864399361 -->
<!-- type: tool -->

> **Under 15 minutes** to train the baseline on one machine with eight H100 GPUs

**Jason Stock of NVIDIA Research released miniwx, a small open codebase for training global probabilistic weather models.** The baseline has 141 million parameters and works at 2.8° resolution, which is very coarse. NVIDIA describes its skill as comparable to the European Centre's ensemble forecast at the same resolution. On the project's own score, where zero means equal, the 15-minute baseline is slightly behind at −4.53.

The point is quick experiments. In one 8-hour session, 72 runs of 5 minutes each were used to test changes to the model. The code is Apache-2.0 and suits people who want to study how these models learn.

[Project page](https://nvlabs.github.io/miniwx) · [Code](https://github.com/nvlabs/miniwx) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539804936864399361)

### 9. Seven uses for language models in Earth and space science
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7532443177472032768 -->
<!-- type: news -->

**Enrico Camporeale and Jacob Bortnik published an opinion piece in *Eos* on seven ways to use large language models (LLMs) in Earth and space science.** The seven are coding, writing, working through calculations, searching the literature, learning, analyzing data and formalizing reasoning. The last is the least obvious: ask the model for hidden assumptions, rival explanations and the observations that would separate them. Craig Ferguson, who shared the piece, says it echoes how Eric Wood ended research discussions.

The authors warn that these tools invent sources and make subtle coding errors, so scientists must check everything. They also advise against uploading unpublished work to commercial systems.

[Article](https://eos.org/opinions/seven-ways-to-use-llms-in-the-earth-and-space-sciences) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7532443177472032768)

### 10. HydroSHEDS v2 plans global coverage by the end of 2027
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540925552963239936 -->
<!-- type: data -->

> **21 million** river reaches in the Americas, the first region released

**The HydroSHEDS team published a review of 2026 and said the global release of version 2 is expected by the end of 2027.** HydroSHEDS is a widely used set of river networks and catchment boundaries derived from elevation data. Version 2 for the Americas came out on July 9, 2026. It holds about 21 million river reaches covering more than 35 million km of waterways.

The team counts over 50,000 downloads so far. Updated versions of HydroATLAS and HydroRIVERS, which add information about rivers and their catchments, are planned later. Anyone working outside the Americas still needs version 1 for now.

[Review of 2026](https://recap2026.hydrosheds.org/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540925552963239936)

### 11. Adding hyperspectral images to a satellite foundation model improves crop maps
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540726005062217728 -->
<!-- doi: 10.48550/arxiv.2605.21075 -->
<!-- type: paper -->

> **3.8 points** gained in European crop mapping by adding hyperspectral images to Sentinel-2

**Nassim Ait Ali Braham from the Technical University of Munich and colleagues posted a preprint on arXiv (2026) on adding hyperspectral imagery to Earth observation foundation models.**

**Summary.** Foundation models are large models trained once on broad data and then adapted to many tasks. Those for Earth observation mostly use radar and multispectral images, which have a few broad wavelength bands. Hyperspectral images record hundreds of narrow bands, but models built for them were trained on that data alone. The authors combined the two. Their dataset, SpectralEarth-MM, matches images from three hyperspectral sensors (EnMAP, EMIT and DESIS) with Sentinel-1 radar, Sentinel-2, and Landsat optical and surface temperature data. It covers about 2 million locations, roughly 20% of the global land surface, and exceeds 40 TB. They trained SpectralEarth-FM on it, then froze the model and tested it on 10 hyperspectral tasks and 7 tasks from PANGAEA, a standard benchmark.

**Findings.** Scores are mean intersection over union (mIoU), the overlap between mapped and true classes, where 100% is perfect.

On the hyperspectral tasks, the best version had an average rank of 1.4 among 11 models. It led on all six EnMAP tasks. On US crop types it scored 74.0%, against 70.9% for the best earlier model. It also scored well on images from Hyperion, a sensor it never saw in training, but came fourth on images from another unseen sensor, Gaofen-5.

Combining sensors helped. With matched images of the same places, using EnMAP and Sentinel-2 together scored 70.2% on European crops, against 66.8% for EnMAP alone and 66.4% for Sentinel-2 alone. For French forest types, the pair reached 72.9%, against 71.1% and 69.4%. For the two crop tasks, Sentinel-2 alone came within 0.4 points of EnMAP. The authors credit its finer resolution and red-edge bands. Hyperspectral data had a clearer edge for forest types.

On PANGAEA, the same version had the best average rank, 3.43 among 18 models. The lead was not uniform: it ranked first on only one of the seven tasks.

**Caveat.** A plain U-Net trained from scratch still beat it on three PANGAEA tasks. The gap was widest for farm field mapping, at 46.3% against 28.4%. The authors also left out three PANGAEA tasks whose results they could not reproduce.

![World map of the hyperspectral image locations in the training dataset, colored by sensor](figures/11-fig2.png)

*Figure 2 from Ait Ali Braham et al. (2026). Training locations span every inhabited continent, but coverage is uneven and differs by sensor. License: CC BY.*

[Paper](https://arxiv.org/abs/2605.21075) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540726005062217728)

### 12. Greening cools cities most where vegetation is sparse and air is dry
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540710067826954240 -->
<!-- doi: 10.1073/pnas.2620906123 -->
<!-- type: paper -->

> **70 to 85%** of urban cores fall below the greenness linked to stronger cooling

**Baoling Gui from The Hong Kong Polytechnic University and colleagues published a paper in *Proceedings of the National Academy of Sciences* (2026) on how vegetation cools cities.**

**Summary.** The authors trained a machine learning model on several years of satellite data from 100 cities. They then varied the vegetation in the model to see how daytime land surface temperature responded.

**Findings.** More vegetation means cooler surfaces, but each extra bit of green helps less once the enhanced vegetation index, a satellite measure of greenness, passes roughly 0.3 to 0.5. Hot, dry, sunny settings show about twice the cooling response of humid or low-energy ones.

Timing matters too. In the median city, rapid surface warming comes about 34.5 days before rapid leaf growth. Shifting spring growth earlier in the model lowered the hottest daytime surface temperatures only modestly, by up to about 0.15 to 0.19 °C.

**Caveat.** These are surface temperatures, not air temperatures, and the effects come from a fitted model rather than from planting trials.

Based on the abstract.

[Paper](https://doi.org/10.1073/pnas.2620906123) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540710067826954240)

### 13. News stories can supply missing urban flood depths, with limits
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541038353622900736 -->
<!-- doi: 10.1016/j.jhydrol.2026.137021 -->
<!-- type: paper -->

> **0.25 m** average error between single reported depths and modeled depths in Mumbai

**V.V. Aaritha from the Indian Institute of Technology Madras and colleagues published a paper in *Journal of Hydrology* (2027) on extracting flood depths from online media.**

**Summary.** Urban flood models are hard to validate because few depths are measured during a flood. The authors asked whether news coverage could fill the gap. They collected English-language Google News articles and YouTube descriptions for 17 monsoon events in Mumbai between 2019 and 2024. For each relevant article they took a full-page screenshot and read the text from the image. A locally run language model, LLaMA-3, then pulled out pairs of place and depth, with fixed rules as a backup. Phrases such as "knee-deep" became ranges in meters, based on an adult 170 cm tall. A separate check flagged values the source sentence did not support. The authors compared the results with a two-dimensional HEC-RAS flood model. They calibrated that model on the flood extent seen by the Sentinel-1 satellite. They then repeated the work for the December 2023 Cyclone Michaung flood in Chennai, where water level sensors gave measured depths.

**Findings.** YouTube descriptions named flooded places but gave no depths, so every depth came from news articles. Only 9 of the 17 Mumbai events had any depth information. In all, 317 place mentions and 90 depth records could be compared.

- Nearly all of the reported places (99.7%) were also flooded in the model within 500 m.
- For the 24 records with a single depth, R² was 0.68, with a 95% interval from 0.37 to 0.92. The average error was 0.25 m.
- Across all 90 depth records, the modeled depth fell inside the reported range 75% of the time.

In Chennai, R² was 0.99 against the model and 0.95 against the sensors, but each score rests on only six records. When depth ranges were included, just 12.5% of eight records matched the sensors. The authors suggest that a news report names a whole neighborhood, while a sensor measures one point.

The check for unsupported values did not transfer well. With the Mumbai settings, it caught only 17% of the false locations in Chennai. After recalibration on Chennai text, it caught 83%.

**Caveat.** The Mumbai comparison tests agreement with a model, not with measured depths, and that model leaves out the storm drains. News also favors severe floods and well-known places, so quieter areas are missed. Articles in Tamil, Marathi and Hindi were not used.

The figures cannot be reused here. Open Figure 15 in the paper, which compares reported, modeled and measured depths in Chennai.

[Paper](https://doi.org/10.1016/j.jhydrol.2026.137021) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541038353622900736)

### 14. A reshared post whose original content was not saved
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7536607536754438144 -->
<!-- type: news -->

**Jeffrey Arnold of ENTARIAN reshared a post by Wathela Alhassan and added only a short expression of amazement.** The saved copy holds Arnold's comment but not the post underneath it, and it has no link, title or image description. There is therefore nothing here to summarize, and guessing at the topic would be misleading. To see what caught your eye, open the original through the link below. If it turns out to be a paper or a dataset, saving that post directly will bring its text into a later issue.

[LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7536607536754438144)

### 15. Four gaps keep National Water Model forecasts from being used
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541168558014148608 -->
<!-- doi: 10.1111/1752-1688.70161 -->
<!-- type: paper -->

> **60%** of community resilience stakeholders interviewed had never heard of the National Water Model

**Daniel P. Ames from Brigham Young University and colleagues published a review in *JAWRA Journal of the American Water Resources Association* (2026) on turning national water forecasts into something people can use.**

**Summary.** The US National Water Model forecasts streamflow for 2.7 million river reaches and produces about 5 terabytes of output a day. Its skill keeps improving, but few people outside the modeling community can work with it. The authors belong to a cooperative institute of about 30 partners, CIROH, which the National Oceanic and Atmospheric Administration (NOAA) set up in 2022. They review the software built there and sort it by four gaps: access, trust, reproducibility and expertise. They also look at what artificial intelligence changes. This is a review of the group's own tools and related work, not a new experiment.

**Findings.** Each gap has a concrete cause and at least a partial fix:

- **Access.** Files are stored by time step, so one river's history means opening files that cover every reach. The 1979 to 2022 simulation alone spans about 367,920 files. Reordered files, cloud formats and a query service now return a single reach directly.
- **Trust.** Between model versions 1.0 and 2.1, the share of sites with acceptable bias rose from 31% to 52%. Evaluations still find peak flows too low, and skill falls for larger, rarer floods. In one study, correcting the output with an LSTM raised median NSE from 0.62 to between 0.73 and 0.75 across 531 CAMELS basins.
- **Reproducibility.** One graduate student spent two weeks trying to compile the next-generation framework. A packaged version, NextGen In A Box, cuts setup to under an hour, and 95% of workshop attendees ran it within 30 minutes.
- **Expertise.** Shared platforms and AI coding assistants let hydrologists build web tools without a software team. One student with no mobile experience built a forecast app this way.

The authors note that services built for people, such as clear data interfaces and catalogs, turned out to be what AI agents need as well.

**Caveat.** The accuracy gains come from past simulations, not live forecasts, and mostly from basins with little human influence. Performance in regulated and urban basins, where many decisions are made, is less well known. The review also leaves open who is responsible when an AI-written flood advisory is wrong.

![Drawing of a broken bridge between hydrologic research and operational water management, with four labeled gaps](figures/15-fig1.png)

*Figure 1 from Ames et al. (2026). The review is organized around the four breaks in this bridge: access, trust, reproducibility and expertise. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1111/1752-1688.70161) · [CIROH blog](https://hub.ciroh.org/blog/jawra-r2o-gaps/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541168558014148608)

### 16. Catchment science conference in June 2027 is taking applications
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541155812988203008 -->
<!-- type: event -->

> **May 23, 2027** is the last day to apply

**The Gordon Research Conference on Catchment Science is open for applications and abstracts for its meeting on June 20 to 25, 2027.** It takes place at Proctor Academy in Andover, New Hampshire. The theme is catchment science beyond boundaries in space, scale and discipline.

The organizers describe it as small, with about 130 people who all stay on campus, which leaves time for real discussion. A two-day seminar run by and for graduate students and postdocs comes just before, on June 19 and 20. The conference warns that meetings can fill up before the deadline, so apply early.

[Program and application](https://www.grc.org/catchment-science-interactions-of-hydrology-biology-and-geochemistry-conference/2027) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541155812988203008)

### 17. A graph network routes Arizona streamflow better than a standard routing model
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541207371327418368 -->
<!-- doi: 10.5194/hess-30-7985-2026 -->
<!-- type: paper -->

> **21 of 23** gauges where RiverGraphNet beat the volume-corrected routing model

**Mohammad A. Farmani from the University of Arizona and colleagues published a paper in *Hydrology and Earth System Sciences* (2026) on routing runoff through river networks with a graph neural network.**

**Summary.** Land surface models produce runoff on a grid. A routing model then moves that water down the river network to give streamflow. Conventional routing relies on fixed parameters that may not suit complex rivers. The authors built RiverGraphNet, which treats river reaches as connected nodes and learns how much each upstream neighbor matters. They tested it in the Salt–Verde watershed in Arizona with runoff from the Noah-MP land surface model. The main comparison was RAPID, a common physics-based routing model given the same runoff. They scored both at 23 US Geological Survey (USGS) gauges, on dates kept out of training. The score is a KGE skill score, where 1 is perfect and values below 0 are worse than always predicting the mean flow.

**Findings.** The best version had a mean score of 0.70, against −0.29 for RAPID. Much of RAPID's trouble was total volume. Once each gauge was corrected for that, RAPID rose to 0.29, but RiverGraphNet still won at 21 of 23 gauges. It also beat the National Water Model at most gauges.

Peaks improved most. The error in peak flow was 6.1%, against 293.7% for RAPID. The error in mean flow was 7.7%, against 52.5%.

Two design choices stand out:

- **Memory.** Versions that saw 7 or 14 days of past runoff were among the best, but the differences were small, and 30 days brought no gain.
- **Training target.** Training on squared error gave the best overall scores and peaks. Training on a KGE-based target gave better low flows, with an error of 38.8% instead of 77.3%.

**Caveat.** The model does not conserve mass, so it may be fixing errors in the runoff rather than routing better. All test gauges were also used in training, so the results say nothing about ungauged rivers. RAPID was not recalibrated for this basin, which makes it an easier target.

![Box plots of skill scores for fifteen RiverGraphNet versions beside RAPID and the National Water Model](figures/17-fig6.png)

*Figure 6 from Farmani et al. (2026). Every version of the graph network scores higher and varies less between gauges than the two benchmarks at right. License: CC BY 4.0.*

![Two maps of skill at each gauge in the Salt–Verde watershed, for the graph network and for RAPID](figures/17-fig7.png)

*Figure 7 from Farmani et al. (2026). "GAT" is RiverGraphNet. RAPID's lowest scores (dark blue) are mostly along the northern, Verde side. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/hess-30-7985-2026) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541207371327418368)

### 18. XGBoost 3.5 explains predictions faster and predicts uncertainty
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541063186255499264 -->
<!-- type: tool -->

**The XGBoost developers released version 3.5.0, with faster explanations and new training objectives.** Ron Wettenstein, who contributed the change, reports that Shapley values, which show how much each input drives a prediction, now compute 1.5 to 1.9 times faster on a CPU. Shapley interaction values are 1.6 to 4.9 times faster.

A new objective, `reg:normal`, predicts both a mean and a variance, which helps when you need uncertainty. One default changed: categorical features now use one-hot splits, so results may shift after an upgrade. Set `max_cat_to_onehot=4` to get the old behavior back.

[Release notes](https://xgboost.readthedocs.io/en/latest/changes/v3.5.0.html) · [Method preprint](https://arxiv.org/abs/2605.04497) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541063186255499264)

### 19. Input data choice shapes fine-scale water storage maps from GRACE
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541546633092648962 -->
<!-- doi: 10.5194/hess-30-8065-2026 -->
<!-- type: paper -->

> **0.65** mean NSE against the original GRACE signal for the best input combination

**Shuxian Liu from the Technical University of Munich and colleagues published a paper in *Hydrology and Earth System Sciences* (2026) on how input data affect downscaled GRACE water storage in Central Asia.**

**Summary.** GRACE satellites measure changes in total water storage, but only at about 300 km and roughly once a month. Many studies sharpen these data with finer precipitation and evapotranspiration (ET) data, and few test how much that choice matters. The authors did so for about 120,000 km² of the upper Syr Darya region, covering the Naryn and Kara Darya basins and the Fergana Valley, from April 2002 to December 2023. They produced daily storage changes on a 1 km grid from four sets of inputs. Three were single products: GLDAS, FLDAS-CA and ERA5-Land. The fourth, called Mix, joined MSWEP precipitation with GLEAM ET. All four used the same river discharge data.

**Findings.** All four versions followed the seasonal and year-to-year swings in GRACE, but Mix did best on most tests. When the fine maps were averaged back to the coarse grid, mean NSE was 0.65 for Mix, 0.62 for GLDAS, 0.60 for ERA5-Land and 0.57 for FLDAS-CA.

Each single product left its own mark:

- **GLDAS** kept blocky grid patterns.
- **FLDAS-CA** underestimated long-term declines and seasonal swings.
- **ERA5-Land** added day-to-day noise and tends to overestimate precipitation.

Daily values are the weak point. Against an independent daily GRACE solution, correlation was only 0.24 to 0.34. It passed 0.60 for Mix after averaging over 5 days, and reached about 0.8 after 30 days. Mix also tracked a heavy snowfall in January 2006 better than the others.

Fast changes in storage agreed only loosely with satellite soil moisture. The mean correlation was 0.31 for Mix and lower for the rest.

**Caveat.** There were no ground measurements to test against. The authors stress that a 1 km daily grid does not mean real detail at 1 km or one day, because most inputs are coarser than that. They advise caution with individual daily changes.

![Maps of October 2023 storage change from GRACE and four downscaled versions, then maps of NSE for each version](figures/19-fig6.png)

*Figure 6 from Liu et al. (2026). The lower maps show agreement with GRACE. Blue is good, and most of the basin is blue for Mix (panel m), with weak spots in the center and far east. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/hess-30-8065-2026) · [Related ET study](https://hess.copernicus.org/articles/30/4529/2026/) · [Related book chapter](https://link.springer.com/chapter/10.1007/978-3-032-29989-5_10) · [State of the Climate 2025](https://journals.ametsoc.org/view/journals/bams/107/8/BAMS-D-26-0141.1.xml) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541546633092648962)

## Keep up this week

### 20. Linking groundwater to a land surface model changes simulated evapotranspiration
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7297565283131535360 -->
<!-- doi: 10.1029/2024ms004415 -->
<!-- type: paper -->

> **Almost twice** the evapotranspiration at one wet site once groundwater was connected

**Fadji Z. Maina from NASA Goddard Space Flight Center and colleagues published a paper in *Journal of Advances in Modeling Earth Systems* (2025) on coupling a groundwater model to NASA's land surface modeling system.**

**Summary.** Many land surface models let water drain down out of the soil but never let groundwater come back up or move sideways. That matters where plants draw on deep water, or where pumping lowers the water table. The authors joined ParFlow, which simulates three-dimensional flow below ground, to the Noah-MP land model inside NASA's Land Information System (LIS). They ran the coupled system, ParFlow-LIS, over the High Plains aquifer in the central United States at 1 km resolution, from October 2000 to October 2022. They compared it with LIS alone. A separate one-year run added pumping and irrigation.

**Findings.** The coupled model showed detail that LIS alone missed. Valleys collect water from higher ground, so they came out wetter and greener, with more ET. At one test point, ET was almost double that of LIS and peaked a month earlier, because wetter soil started the growing season sooner.

The two models also differ in how storage relates to the surface. In ParFlow-LIS, leaf area and underground storage rose and fell together across most of the aquifer. In LIS, that link was close to zero in the center of the domain, because plants there cannot reach the deeper water.

Pumping showed the sharpest contrast:

- **LIS alone:** irrigation raised soil moisture and ET, and storage increased by up to 140 mm in places.
- **ParFlow-LIS:** storage fell near wells, by up to 10 mm at some points. ET dropped by as much as about 0.5 mm per day in areas that were not irrigated.

Where water is plentiful, the two models behave alike, so the simpler one is enough there.

Against satellite data, the coupled model's soil moisture was closer to observations. Results for leaf area and ET were mixed by region, and LIS did better in some of them.

**Caveat.** This is a test of the model, not a reconstruction of the aquifer. The long-term decline from decades of pumping was left out, so the authors did not compare storage with GRACE or well data.

![Four maps of the High Plains showing how leaf area and evapotranspiration correlate with underground storage in each model](figures/20-fig4.png)

*Figure 4 from Maina et al. (2025). Dark blue means the surface and the groundwater move together. LIS alone (right) has pale and red areas where the link is missing. License: CC BY.*

![Six maps of the effect of pumping and irrigation on soil moisture, evapotranspiration and storage in the two models](figures/20-fig7.png)

*Figure 7 from Maina et al. (2025). Red means pumping and irrigation lowered the value. Evapotranspiration falls widely in ParFlow-LIS (panel e). Color scales differ between rows. License: CC BY.*

[Paper](https://doi.org/10.1029/2024ms004415) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7297565283131535360)

### 21. A gap-free satellite soil moisture record changes some long-term trends
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7285596027603062784 -->
<!-- doi: 10.5194/essd-17-4305-2025 -->
<!-- type: data -->

> **0.72** global median correlation between the gap-filled data and ground sensors

**Wolfgang Preimesberger from TU Wien and colleagues published a paper in *Earth System Science Data* (2025) on a gap-filled version of the European Space Agency (ESA) soil moisture record.**

**Summary.** The ESA Climate Change Initiative record merges many satellites, but it has holes. Satellites cannot read soil moisture well when the ground is frozen or under dense forest, and there were few sensors in the 1990s. Those holes can distort averages and trends. The authors filled them for January 1991 to December 2023, using only the soil moisture data themselves. A smoothing method predicts each missing value from its neighbors in space and time. Frozen periods are filled with a straight line between autumn and spring. In rainforests, normally masked, they kept lower-quality readings as anchor points. Every filled value has an uncertainty estimate. The saved post linked to the preprint; this entry uses the published paper.

**Findings.** The filled record matches ground sensors about as well as the original one, with a global median correlation of 0.72 and a typical error of 0.05 m³/m³. As a second test, the authors cut the same holes into a complete model dataset and refilled them. The median correlation with the true values was 0.81, or 0.89 with frozen periods left out.

Filling the gaps changes the climate story in places. The global trend from 1991 to 2023 shifts from drying to neutral. In the far north, it switches from slight drying to strong wetting, which disagrees with one of the two reanalyses used for comparison. Large parts of Russia, Alaska and Canada now show significant wetting where no significant trend appeared before. Only about 3% of the significant trends reverse direction outright.

**Caveat.** Mountains and other places with few readings remain weak. On the Tibetan Plateau, the filled values vary little and often contradict ground data. Smoothing can also blur small extreme events. The authors do not consider the uncertainty estimates final, and those for some rainforest areas are too low. Flags in the files mark which values were filled and which come from the frozen-season line.

![World maps of soil moisture and its uncertainty on one day in 2007, before and after gap filling](figures/21-fig6.png)

*Figure 6 from Preimesberger et al. (2025). The north and the tropics are empty before filling (top) and complete after (bottom), with higher uncertainty there. License: CC BY 4.0.*

![World maps of soil moisture trends before and after gap filling, and a map of what changed](figures/21-fig10.png)

*Figure 10 from Preimesberger et al. (2025). Blue wetting trends appear across the north after filling (panel b). Panel c shows where trends changed. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/essd-17-4305-2025) · [Data](https://doi.org/10.48436/hcm6n-t4m35) · [Code](https://github.com/TUW-GEO/pytesmo) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7285596027603062784)

### 22. Elevation and night lights reproduce a groundwater map of Chittagong
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7297874729003102208 -->
<!-- doi: 10.1016/j.gsd.2025.101417 -->
<!-- type: paper -->

> **Over 45%** of the explained variation in groundwater storage came from elevation

**Mohammed Sakib Uddin from the University of Chittagong and colleagues published a paper in *Groundwater for Sustainable Development* (2025) on predicting groundwater storage in Chittagong City, Bangladesh.**

**Summary.** Groundwater under central Chittagong fell by 4.15 m between 2009 and 2016, according to an earlier study, but well records are not openly available. The usual substitute is GLDAS, a NASA land model that takes in GRACE satellite data. Its grid is so coarse that only two cells cover the city. The authors took 69 cells from the wider region and used a geostatistical method, empirical Bayesian kriging, to turn them into a finer map. They then trained models to reproduce that map from data with more local detail: Landsat measures of vegetation, built-up land, open water and urban heat, plus elevation, distance to streams and the brightness of lights at night. Three of the models combine many decision trees: Bagging, XGBoost and CatBoost. A simple neural network served as the comparison. The data cover March and December 2022, standing for summer and winter. Of 4,319 points, 80% were used for training and 20% for testing.

**Findings.** All three tree-based models matched the test points closely, with R² between 0.961 and 0.969 and errors of about 1.6 to 1.8 mm. The neural network did worse, with a test R² of 0.763 in summer and 0.875 in winter. The best model changed with the season: Bagging was slightly ahead in summer and CatBoost in winter, though the gaps are very small.

Elevation was the strongest predictor in both seasons and explained over 45% of the variation. Night lights followed at about 35%. The Landsat measures added little, at less than 5%. Lower ground had more storage, so the map shows storage falling from the south of the city to the north. Mean storage was higher in winter than in summer, which the authors link to recharge during the wet season.

Storage was also higher where night lights were brighter. Earlier studies found the opposite. The authors suggest that the nearby streams and rivers may explain it. They add that the southern areas with more groundwater are also closer to the sea, and so more exposed to salt water.

**Caveat.** No well measurements were used, so the scores show how well the models copy a smoothed GLDAS map, not how well they predict real groundwater. The inputs also leave out pumping rates and soil properties. The authors say the maps still need checking against field data.

The figures cannot be reused here. Open Figure 12 in the paper, which sets the GLDAS-based map beside each model's prediction.

[Paper](https://doi.org/10.1016/j.gsd.2025.101417) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7297874729003102208)

### 23. A list of 40 tools for literature reviews
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7297588246765568000 -->
<!-- type: tool -->

**Muhammad Muneeb shared a list of 40 tools for literature reviews, sorted by task.** The groups are writing, finding papers, reading papers, managing references, extracting data and analyzing data. Familiar names such as Google Scholar, Zotero, Overleaf and NVivo sit beside newer AI services such as Undermind, SciSpace, Litmaps and Scholarcy.

It is a list of names only. It does not compare the tools, give prices or say which ones the author has tested, and SciSummary appears twice. Use it as a starting point when one step of a review is slowing you down. The post is from the backlog, so check that a tool still exists before relying on it.

[LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7297588246765568000)

### 24. Global drought indices to 2100 are ready to download
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7298000264689582083 -->
<!-- doi: 10.1038/s41597-025-04612-w -->
<!-- type: data -->

> **23 climate models** and four emissions scenarios, in one global drought dataset

**Diogo S. A. Araujo from Rutgers University and colleagues published a paper in *Scientific Data* (2025) on a global dataset of past and future drought indices.**

**Summary.** Existing global drought datasets mostly cover the past or use few models and scenarios. The authors wanted one that lets people compare models, scenarios and drought lengths up to 2100. They started from NASA's downscaled climate projections (NEX-GDDP-CMIP6) at 0.25°, about 25 km. For each of 23 climate models they calculated two monthly indices. The Standardized Precipitation Index (SPI) uses precipitation alone. The Standardized Precipitation Evapotranspiration Index (SPEI) subtracts potential evapotranspiration, so it also responds to warming. Both cover 1980 to 2100, with accumulation periods of 3, 6 and 12 months. The four scenarios run from low emissions (SSP1-2.6) to very high (SSP5-8.5).

**Findings.** The main product is the data: about 800 GB of monthly map files, free to use under a CC BY 4.0 license. The paper does not report where drought gets worse. That is left to users.

Three choices affect how to read the values:

- **Baseline.** Future values are measured against 1980 to 2014. An SPI of −2 in 2090 means extreme by the standards of that period, not of 2090.
- **Range.** Values run from −5 to 5 instead of the usual −3 to 3, to leave room for large changes late in the century.
- **Events.** The authors suggest counting a drought from when the index drops below zero until it turns positive again, provided it reaches −1 or lower in between.

To check the data, the authors compared drought severity, duration and number of events with those from ERA5-Land, a reanalysis, for 1980 to 2014. They did this in six regions: the contiguous United States, the Amazon, Europe, southern Africa, China and Australia. The models vary, but their results fall in the same range as ERA5-Land.

**Caveat.** The check is broad. It shows realistic ranges, not that the data reproduce particular droughts, which climate models are not built to do. It also used SPEI only. In the figure below, many models sit lower than ERA5-Land, which suggests somewhat milder droughts. The authors say some uses may need further validation.

![Box plots of drought severity from 23 climate models beside ERA5-Land in six regions](figures/24-fig2.png)

*Figure 2 from Araujo et al. (2025). The model boxes (red) mostly stay within the gray ERA5-Land range, but often sit below the ERA5-Land box (black). License: CC BY.*

[Paper](https://doi.org/10.1038/s41597-025-04612-w) · [Data](https://doi.org/10.7927/4es0-1v73) · [Code](https://github.com/HydroReS/Droughts) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7298000264689582083)

### 25. Upper Ganga flow could rise by half under very high emissions
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7297719602946457600 -->
<!-- doi: 10.1016/j.pce.2025.103887 -->
<!-- type: paper -->

> **50.2%** projected increase in total flow by 2076 to 2100 under very high emissions

**Rajeev Ranjan from the Indian Institute of Technology Roorkee and colleagues published a paper in *Physics and Chemistry of the Earth* (2025) on how climate change may alter flow in the upper Ganga basin.**

**Summary.** The upper Ganga is fed by rain, snow and glaciers in the Himalaya. The authors studied the basin down to Devprayag, where the Bhagirathi and Alaknanda rivers join. They used SPHY, a gridded model that tracks rain runoff, snowmelt, glacier melt and baseflow separately. It estimates melt from air temperature. They calibrated it by hand on daily discharge from 2000 to 2007 and tested it on 2008 to 2013. R² was 0.69 for calibration and 0.86 for the test, although the model missed some of the peaks. They then drove it with the average of 13 bias-corrected CMIP6 climate models, under a middle scenario (SSP2-4.5) and a very high emissions scenario (SSP5-8.5). Changes are measured against 1985 to 2014.

**Findings.** In the reference period, simulated flow averaged 792 m³/s. Rain supplied about 64% of it, snowmelt 15%, glacier melt 11% and baseflow 10%.

The two scenarios lead to very different rivers by 2076 to 2100:

- **Total flow** rises by 10.4% under the middle scenario and by 50.2% under very high emissions.
- **Rain runoff** rises by 24.2% and 53.4%.
- **Snowmelt** falls by 38.4% and 57.5%.
- **Glacier melt** falls by 3.7% under the middle scenario but rises by 89.7% under very high emissions.
- **Baseflow** falls by 4.5% and rises by 88.1%.

Snowmelt declines in every period and in both scenarios. The increase in flow therefore comes mainly from rain, with extra glacier melt adding to it under very high emissions. Under the middle scenario, total flow barely changes at first (-0.9% for 2016 to 2045). The authors point to a greater risk of floods and to changes in when water is available.

**Caveat.** The model keeps glacier area fixed, although real glaciers shrink as they melt. The authors list this among the sources of uncertainty. The paper reports the average of the 13 climate models and does not show how far they disagree. One sentence in the text swaps the snowmelt and glacier shares; the shares above come from the flow values and match the abstract.

The figures cannot be reused here. Open Figure 5 in the paper, which shows how each source of flow changes through the year in both scenarios.

[Paper](https://doi.org/10.1016/j.pce.2025.103887) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7297719602946457600)

### 26. Review-it offers automated feedback on manuscripts before submission
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7298319048407187459 -->
<!-- type: tool -->

**Muhammad Muneeb recommended Review-it, a web service that uses AI to review a manuscript before you submit it.** You log in, upload the file, read the weaknesses it lists, look at a suggested fix for each one, and accept the fixes you want. The site is still online and also advertises a tool for finding journals.

The post offers no evidence of how good the reviews are, so treat them as a checklist and not as a verdict. Uploading unpublished work to an AI service may also conflict with journal or co-author rules. Read the site's data policy first, and check whether your target journal asks you to disclose AI use.

[Review-it](https://www.review-it.ai) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7298319048407187459)

### 27. Modeling runoff improves early warning for moderate floods, not large ones
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7298677295064457216 -->
<!-- doi: 10.3390/w17050625 -->
<!-- type: paper -->

> **0.60 against 0.35** average precision for runoff-based and rainfall-based warnings with observed weather

**Zaved Khan from CSIRO, Australia's national science agency, and colleagues published a paper in *Water* (2025) on using a national runoff model to warn of floods up to seven days ahead.**

**Summary.** Australia's Bureau of Meteorology issues a flood watch up to four days before a possible flood. The authors asked whether runoff from AWRA-L, a national water balance model on a 5 km grid, could support it. They tested 75 unregulated catchments in Queensland, all smaller than 7,500 km². A warning was issued when predicted runoff passed a high threshold within 3, 5 or 7 days. The thresholds were the 95th percentile of daily runoff, for minor to moderate floods, and the 99th, for larger ones. The benchmark used rainfall alone. The team ran both first with observed weather, to find the best possible skill, and then with a 100-member weather forecast for 2016 to 2018.

**Findings.** Two scores matter here. Precision is the share of warnings followed by a flood. The hit rate is the share of floods that were warned about.

With observed weather, runoff was clearly better. For moderate floods over 3 days, precision was 0.60, against 0.35 for rainfall. Rainfall had a slightly higher hit rate, 0.69 against 0.62, but only because it issued far too many warnings.

With real forecasts, the gap narrowed. At the same setting, runoff reached a precision of 0.48 and a hit rate of 0.46, against 0.41 for both with rainfall. For larger floods, the two methods were about equal. The authors think big floods depend mostly on heavy rain, so how wet the catchment is beforehand matters less. AWRA-L may also be poor at simulating large floods.

Skill barely changed between 3-day and 7-day windows. That does not mean day 7 is as predictable as day 3. A window counts as correct whenever the flood falls inside it, so the first few days probably supply most of the skill.

**Caveat.** AWRA-L does not route water down rivers, so large catchments were left out. The test period was short, and with forecasts even the better method missed more than half of the moderate floods.

![Scatter plots of precision against hit rate at 75 sites for runoff-based and rainfall-based warnings](figures/27-fig4.png)

*Figure 4 from Khan et al. (2025). This is the test with observed weather. Runoff (orange) lies near the no-bias diagonal, while rainfall (blue) catches more floods but gives more false alarms. License: CC BY 4.0.*

[Paper](https://doi.org/10.3390/w17050625) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7298677295064457216)

### 28. Oregon's 2020 fires cut evapotranspiration most where more land burned
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7216119672042086401 -->
<!-- doi: 10.1016/j.jhydrol.2024.131612 -->
<!-- type: paper -->

> **10.7 to 40.2%** drop in evapotranspiration in the first year after the fires

**Hyunwoo Kang from Oregon State University and colleagues published a paper in *Journal of Hydrology* (2024) on how the 2020 wildfires changed the water balance in western Oregon.**

**Summary.** In September 2020, fires burned more than 490,000 ha on the west side of the Cascades, an area that supplies drinking water, farms and hydropower. The authors studied nine burned catchments and four unburned ones. They compared 2001 to 2020 with the two years after the fires, using streamflow records and satellite-based precipitation and ET. Their main measure was the evaporative index, the share of precipitation that returns to the air as ET. They placed each catchment on the Budyko curve, which gives the expected index for a given climate, and measured how far it moved. A random forest model then ranked what controls the index across 124 smaller sub-watersheds.

**Findings.** ET fell in every burned catchment, by 10.7 to 40.2% in the first year and 6.1 to 32.0% in the second. The largest increases in runoff were 16.1% in 2021 and 19.8% in 2022, both in the same catchment.

How much burned mattered most. The area burned explained 91% of the variation in the evaporative index shift in 2021 and 95% in 2022. Burn severity explained 70% and 76%. The authors see 20% burned as a rough dividing line. In 2022, the share of precipitation leaving as runoff rose by 0.107 on average above that line, and fell by 0.030 below it.

Before the fires, elevation was the best predictor of the evaporative index. Afterward it was burn severity, followed by slope and elevation. The index dropped steeply from unburned to moderately burned land, then leveled off. Severe burns looked much like moderate ones.

**Caveat.** That leveling off may not be real. The satellite ET product can struggle on hot, burned ground, and nobody has checked it against measurements for these fires. The study covers only two years, and 2022 was much wetter than 2021, which complicates the comparison. Dams in the region may also affect the flow records.

The license does not allow the figures to be reused here. Open Figure 4 in the paper to see how the shift from the Budyko curve grows with burn severity and burned area.

[Paper](https://doi.org/10.1016/j.jhydrol.2024.131612) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7216119672042086401)

### 29. Lost vegetation outweighs soil damage in California post-fire runoff simulations
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7299075280508203008 -->
<!-- doi: 10.1029/2023wr036582 -->
<!-- type: paper -->

> **46%** more surface runoff at Big Sur in year one with both fire effects simulated

**Timothy M. Lahmers from NASA Goddard Space Flight Center and colleagues published a paper in *Water Resources Research* (2025) on simulating how wildfire changes runoff.**

**Summary.** Fire removes plants, which cuts water use. It can also leave soil water-repellent, which sheds rain. Models rarely represent both. The authors added each effect to the Noah-MP land surface model. For vegetation, they fed in satellite measurements of leaf area. For soil, they adjusted how much of the surface the model treats as saturated, according to burn severity, then let it recover. Many model runs with different recovery rates covered the uncertainty. They tested this on two California fires from 2016. The fire near Big Sur burned nearly the whole catchment. The one near Bryson burned a smaller part. Each was compared with a run that ignored fire.

**Findings.** Vegetation loss was the larger effect on the water balance. At Big Sur, transpiration fell by about 32% in the first year. Total ET fell by only 9 to 10%, because bare soil evaporated more. Total runoff rose by 12% with vegetation loss alone, and by 15% with soil damage added.

Soil damage mattered most for surface runoff, the part linked to flash floods. With vegetation loss alone, surface runoff at Big Sur rose by 14%. With both effects it rose by 46%, and individual runs ranged from 36% to 57%. This soil effect had weakened by the second half of the first year. Vegetation effects lasted through the third year.

At Bryson, where less of the catchment burned, the changes were smaller. First-year runoff rose by about 10% with both effects.

**Caveat.** The model was not calibrated, and the authors call its water balance changes more theoretical than exact. It got one key sign wrong: satellite estimates show ET falling over the burned areas from 2016 to 2017, while the model shows a slight rise. The authors suspect that it evaporates too much from bare soil. The first winter after the fires was also wetter than average, so the high observed flows cannot be blamed on fire alone. Two nearby catchments are not enough to generalize.

![Charts of accumulated evapotranspiration and runoff over three years at Big Sur, with maps of the change across the catchment](figures/29-fig9.png)

*Figure 9 from Lahmers et al. (2025). Including fire lowers evapotranspiration (left) and raises runoff (right). The nearly blank bottom maps show how little soil damage adds over three years. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1029/2023wr036582) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7299075280508203008)
