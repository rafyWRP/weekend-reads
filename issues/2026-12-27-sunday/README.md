# Weekend Reads - Hydrology, AI, and Science: Sunday, December 27, 2026

46 min read

## New This Week

### 1. Climate, more than tectonics, sets the shape of rivers worldwide
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539409956681326593 -->
<!-- doi: 10.1126/science.aej3898 -->
<!-- type: paper -->

> **72,017** bedrock catchments used to compare climate and tectonics as controls on river shape

**Adam Smith and colleagues from the University of Glasgow published a paper in *Science* (2026) on what controls how curved river profiles are across the world.**

**Summary.** Most rivers are steep near their source and flatten downstream. The strength of that curve is called concavity, and it is often written as m/n, the ratio of two exponents in the equation for how rivers cut into rock. Many studies assume one fixed value when they use river profiles to read the history of mountains. Earlier global work had linked profile shape to tectonics.

The authors measured m/n in 72,017 bedrock catchments covering about 85 million km², roughly 60% of Earth's continental area. Their method is not sensitive to local or temporary changes along a river. They removed catchments with more than 10% ice cover at the last glacial maximum and kept only those that are mostly upland. They then compared m/n with climate, vegetation, tectonic and rock data.

**Findings.** The average m/n was 0.43, with a standard deviation of 0.16, so a single fixed value hides a lot of variety. Climate explained that variety far better than tectonics did:

- **Climate and plants:** the rank correlation with m/n was 0.56 for the aridity index (higher means wetter), 0.51 for vegetation greenness and 0.49 for precipitation.
- **Tectonics:** it was only −0.07 for relief and −0.08 for expected earthquake shaking.

The pattern follows latitude. Average m/n is about 0.52 at the equator, falls to about 0.4 in the dry belts and rises again to about 0.5 near 50°. The authors' explanation is discharge. In wet regions flow grows quickly downstream, which makes profiles more curved. In dry regions it grows slowly, so profiles are straighter.

Rock type matters too. Catchments on intrusive igneous rock averaged about 0.5, and those on loose sediment or volcanic rock about 0.4. More permeable rock went with lower m/n. The authors think an earlier link to tectonics arose because the measure used then also captured how steep rivers are.

**Caveat.** Tectonic activity is represented by stand-ins such as relief and earthquake hazard, and today's climate stands in for the climate that shaped these rivers over long periods.

![Four panels by latitude showing average river concavity, aridity index, correlations with climate, vegetation and slope, and the number of catchments](figures/01-fig2.png)

*Figure 2 from Smith et al. (2026). River concavity (A) rises and falls with the aridity index (B), peaking at the wet equator. License: CC BY.*

[Paper](https://doi.org/10.1126/science.aej3898) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539409956681326593)

### 2. Claude can now answer questions using satellite and aerial images
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539419292606566402 -->
<!-- type: tool -->

> **10 m** monthly Sentinel-2 imagery worldwide, from January 2017 onward

**Legend AI released Legend Geo, a connector that lets Claude answer questions about a place using satellite and aerial images.** It covers the whole world with Sentinel-2 at 10 m each month, and the United States with 1 m aerial photos from 2010. You add it to Claude with a free Legend account, which allows up to 150 requests a day.

The company shows two examples. At the Stargate data center site in Abilene, Texas, it counted 9 of 17 patches developed by December 2024 and 13 a year later. In Egypt's new capital, it tracked construction across 162 sites. These are the company's own demonstrations, not an independent test.

[Setup guide](https://legend.earth/resources/legend-geo-in-claude) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539419292606566402)

### 3. TACC opens registration for a week of supercomputing training
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539723488757219328 -->
<!-- type: event -->

> **February 22–26, 2027** in-person supercomputing training, with stipends up to $2,000

**The Texas Advanced Computing Center (TACC) will hold its first High Performance Computing Institute on February 22–26, 2027.** It is an in-person course for students, postdocs and faculty. Topics include MPI and OpenMP for parallel programs, CUDA for graphics processors, performance tools, debugging, and reading and writing large files. Participants practice on TACC's Horizon and Vista systems.

Stipends of up to $2,000 are available. The course page could not be opened automatically, so these details come from TACC's post. Check the page for the registration deadline and who qualifies for a stipend.

[Course page](https://tacc.utexas.edu/use-tacc/training/institutes/hpc/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539723488757219328)

### 4. A keynote asks how far AI can go with little soil data
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540123938870337537 -->
<!-- type: event -->

**Sarem Norouzi shared a recording of a keynote from the Soil Health Now! conference on the value of soil knowledge in data-driven modeling.** The talk starts from Rich Sutton's "Bitter Lesson", the argument that general learning methods win once there is enough data and computing power. Norouzi's point is that soil science does not have that much data. It has nothing like the $21 billion Protein Data Bank, or the physics models behind weather reanalysis.

The talk gives two ways to do more with less: machine learning that respects known physics, and distilling a trained model into a readable equation. The recording is free on YouTube.

[Video](https://www.youtube.com/watch?v=ZiJTAUHdcik) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540123938870337537)

### 5. No single satellite can track how wildfires affect coastal water
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7538801084308336640 -->
<!-- doi: 10.3389/fmars.2026.2020587 -->
<!-- type: paper -->

> **49%** of California's 3,600-plus stream gauges are still active

**Amanda Lopez from NASA's Jet Propulsion Laboratory and UCLA published a paper with colleagues in *Frontiers in Marine Science* (2026) on using satellites to monitor what wildfires do to coastal water.**

**Summary.** Fires affect the coast in two main ways. Rain washes ash, soil and pollutants downstream, sometimes as debris flows, and smoke drops particles directly on the sea. Yet watersheds and coasts are often monitored separately, which leaves gaps.

This is a review and a proposal, not a new experiment. The authors describe how fire material reaches the coast and use California as their main example. They compare what current and planned satellites can see, and they map which coasts could be most vulnerable by 2100. The map combines projected fire weather and coastal population with present-day fishing and marine biodiversity.

**Findings.** The California examples show the scale of the problem. The Palisades and Eaton fires of January 2025 burned more than 37,000 acres and about 16,000 structures. Testing afterward found 26 volatile organic compounds in drinking water. After the earlier Woolsey fire, turbidity rose more than fourfold in the first storm. Yet of more than 3,600 stream gauges in the state, only about 49% are active.

No single mission combines the detail, frequency and range of colors needed:

- **PACE** passes almost daily, but its pixels are about 1 km wide.
- **GLIMR**, expected to launch in 2026 or 2027, should give 300 m images up to six times a day.
- **EAGLE VSWIR**, expected in 2029, should give 30 m detail, but only every 16 days.

The authors therefore propose using several satellites together, including thermal and radar missions, and tying them to field samples and models. On the 2100 map, vulnerability is very high along parts of the Mediterranean and in South and Southeast Asia. Much of coastal California rates as high.

**Caveat.** Smoke and clouds block the view just when images are most needed, and many pollutants cannot be seen from space at all. The authors call their index simplified: it uses one scenario, and its fishing and biodiversity layers are present-day data.

![World map of coastlines colored from low to very high projected wildfire vulnerability in 2100](figures/05-fig2.png)

*Figure 2 from Lopez et al. (2026). Red marks very high projected vulnerability, mostly in the Mediterranean and in South and Southeast Asia. License: CC BY.*

[Paper](https://doi.org/10.3389/fmars.2026.2020587) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7538801084308336640)

### 6. Adding evapotranspiration to calibration helps one flux but distorts others
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540215365717606400 -->
<!-- doi: 10.3390/w18243202 -->
<!-- type: paper -->

> **0.10 to 0.49** rise in evapotranspiration NSE when it joined flow in calibration

**Thilina Gurusinghe and colleagues, from the University of Peradeniya and the International Water Management Institute, published a paper in *Water* (2026) on calibrating a river basin model with satellite evapotranspiration.**

**Summary.** A model tuned only to river flow can get the flow right for the wrong reasons. Satellite estimates of evapotranspiration (ET) offer a second check, which matters where gauges are few. The authors tested this with SWAT, a widely used river basin model, in the Kalu Ganga catchment in Sri Lanka.

They calibrated the monthly model in three ways: on streamflow only, on ET from the WaPOR satellite product only, and on both. Each case used five rounds of 500 runs with 17 parameters. They then recalibrated the model with four satellite rainfall products in place of rain gauges, with and without bias correction.

**Findings.** Joint calibration raised both scores above the uncalibrated model. It did not beat the version tuned to a single target on that target.

- **Streamflow NSE in calibration:** 0.90 for flow only, 0.86 for both and 0.82 for ET only. The uncalibrated model already scored 0.83.
- **ET NSE:** 0.10, 0.49 and 0.50 in the same order. The uncalibrated model scored −0.31.

The gain had a price. Joint calibration underestimated total flow volume by 22.9%, against 6.8% for flow only. Using ET also changed where the water went. Percolation fell from 831 mm a year with flow only to between 126 and 222 mm in the two cases that used ET. Surface runoff became the main path, at 1,095 mm in the joint case, which the authors question for a steep forested catchment. In all three cases, the chosen soil water capacity was physically implausible for soils covering about 28% of the area.

Rainfall products were much weaker than gauges. After recalibration, NSE for 2006 to 2013 was 0.83 with gauges, 0.57 with CHIRPS, 0.56 with IMERG, 0.39 with MSWEP and 0.23 with PERSIANN-CDR. Bias correction raised PERSIANN-CDR to 0.77 and CHIRPS to 0.76, but it did not help IMERG.

**Caveat.** Runoff plus ET exceeds gauge rainfall by 700 to 800 mm a year, so the input data do not close the water balance. The internal flows cannot be checked against measurements.

![Three line charts of streamflow and evapotranspiration NSE over five calibration rounds for flow-only, joint and ET-only calibration](figures/06-fig4.png)

*Figure 4 from Gurusinghe et al. (2026). Only the joint case (b) improves both scores together. The two axes in each panel have different ranges. License: CC BY.*

[Paper](https://doi.org/10.3390/w18243202) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540215365717606400)

### 7. A wildfire model replays the 2025 Palisades Fire
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540498964425637888 -->
<!-- type: news -->

**Mohammad Marjani shared one of the first historical simulations from a new 10 m version of WildFirePath, a wildfire spread model.** It starts the January 2025 Palisades Fire from a single ignition point and follows it for five days under the weather of the time. The output is a map of burn probability, with an outline around areas that burned in more than half of the simulations.

By the developer's own account, the model catches much of the westward spread along the coast but underestimates the fire's extent, especially in the northeast. This version is still being validated and is not available to users yet. The team plans to share more past fires. The project website was down when checked for this issue.

[LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540498964425637888)

### 8. Large basins recover from drought at very different speeds
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7534532138889613314 -->
<!-- doi: 10.1093/nsr/nwag624 -->
<!-- type: paper -->

> **468** severe basin-scale droughts tracked from space between 2003 and 2025

**Zhenwu Xu from the Chinese Academy of Sciences and colleagues published a paper in *National Science Review* (2026) on how large river basins regain water after severe drought.**

Droughts are usually judged by how they start and how bad they get. Recovery is studied less. The authors used GRACE and GRACE-FO satellite data, which measure changes in all the water stored in a basin, to follow 468 severe droughts from 2003 to 2025.

Recovery was widespread but uneven. Some basins refilled quickly and others took far longer. Deficits that never closed were concentrated in drylands and in basins with no outlet to the sea. The main control was how much water became available after the drought. Lasting deficits were also linked to repeated droughts and heavy human water use.

In a separate article, the lead author says the study covers 174 basins, and that about 16% of the droughts were still unrecovered after five years. The satellites measure stored water, so they do not show whether ecosystems or economies recovered. Based on the abstract.

[Paper](https://doi.org/10.1093/nsr/nwag624) · [Author's article](https://phys.org/news/2026-12-world-crisis-unequal-drought-recovery.html) · [Data](https://zenodo.org/records/22733465) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7534532138889613314)

### 9. US pavement and rooftops could stress thousands more watersheds by 2070
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540869736272723968 -->
<!-- doi: 10.1029/2025ef007075 -->
<!-- type: paper -->

> **39–98%** projected growth in US impervious area from 2020 to 2070

**Jennifer Costanza and colleagues, from the USDA Forest Service Southern Research Station, published a paper in *Earth's Future* (2026) on how much hard surface the United States may add by 2070.**

**Summary.** Roads, roofs and parking lots stop rain from soaking in. This paper calls a watershed stressed once these impervious surfaces reach 5% of the land upstream. Many projections cover how much land will be developed, but fewer cover how densely it will be paved.

The authors built regional regression models that relate the paved share of developed land in each county to population, income, land use and terrain. They applied them to 20 futures, made from four scenarios of growth and warming and five climate models. They then mapped the results to small watersheds and added up everything upstream.

**Findings.** Total impervious area grows in every scenario, from 108,000 km² in 2020 to between 150,000 and 215,000 km² in 2070. That is a rise from 1.4% of the land to between 2.0% and 2.8%. Both the developed area and its density matter. In the median county, the paved share of developed land rises from 0.21 to 0.28 under high growth and stays the same under low growth.

More watersheds cross the thresholds:

- **Stressed (5 to 10% impervious upstream):** from 1,959 to between 3,342 and 4,368.
- **Impacted or degraded (above 10%):** from 2,083 to between 3,065 and 4,154.

The largest increases are in and around cities and in the central United States, including Chicago, Minneapolis, St. Louis, Atlanta and Houston. In many western counties the paved share falls. The Mid-Atlantic already has 17.5% of its watersheds at least stressed, and the median projection is 22.9%.

Drinking water is affected too. A related study cited in the paper used these projections and found 143 public water intakes in the South that cross the 5% line by 2070.

**Caveat.** The authors describe these as plausible futures, not predictions. They assume today's relationships hold, and they leave out sea level rise and future local policy, such as limits on paving.

![Four US county maps of projected change in the impervious share of developed land by 2070 under different growth and warming scenarios](figures/09-fig5.png)

*Figure 5 from Costanza et al. (2026). Under high growth (HH, bottom right) most central counties become more densely paved, while under low growth (HL) many become less so. License: CC BY.*

[Paper](https://doi.org/10.1029/2025ef007075) · [Data](https://doi.org/10.2737/rds-2026-0059) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540869736272723968)

### 10. How drought arrives matters as much as how much rain is lost
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540890216589410305 -->
<!-- doi: 10.5194/bg-23-9145-2026 -->
<!-- type: paper -->

> **14% vs 3%** productivity lost in Panama from similar rainfall cuts, timed differently

**Mazen Nakad from the Lebanese American University and colleagues published a paper in *Biogeosciences* (2026) on how tropical forests respond to different kinds of drought and to warming.**

**Summary.** Drought experiments often remove a fixed share of rain. Real droughts differ in timing: rain can stop for longer spells within a year, or whole years can be dry. The authors asked whether that difference matters once the total rainfall lost is the same.

They used BiomeE, a forest model that follows water through trees and tracks carbon, at three sites: Barro Colorado Island in Panama, Paracou in French Guiana and Tapajos in Brazil. They cut rain as longer dry spells or as dry years, warmed the air, and then combined the two. The main measure is gross primary productivity (GPP), the total carbon the forest takes up.

**Findings.** Timing changed both the size of the loss and which site suffered most. With about 30% less rain:

- **Longer dry spells** cut GPP by 14% in Panama, 3% in French Guiana and 4% in Brazil.
- **Whole dry years** cut it by 3%, 4% and 13%, so the Brazilian site became the most sensitive.

Warming by 5 °C lowered GPP by 6%, 7% and 9%. Hotter air is also thirstier, and transpiration rose by 15 to 22%. Dry air was not the main reason for the lost productivity, though. When the model held air dryness near today's level, the extra transpiration vanished but 78 to 90% of the GPP loss remained. That points to the direct effect of heat. Trees' carbon reserves fell further than GPP did, to between 72% and 84% of normal.

Combining warming with the strongest rainfall cut made things worse. In Panama, GPP fell by 33% with dry spells and by 17% with dry years.

**Caveat.** These are idealized experiments, not forecasts. Trees could not adapt, carbon dioxide stayed fixed at 400 ppm, and a sudden failure of a tree's water transport did not kill it. Soil depth also matters: swapping the depths of two sites changed which one lost more canopy.

![Three scatter plots of soil water, leaf water potential and productivity against remaining rainfall at three tropical forest sites](figures/10-fig2.png)

*Figure 2 from Nakad et al. (2026). In panel c, the Panama site (blue) loses productivity steadily with longer dry spells (circles) but barely changes with dry years (triangles). License: CC BY.*

[Paper](https://doi.org/10.5194/bg-23-9145-2026) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540890216589410305)

### 11. Ai2 is hiring climate modeling interns for summer 2027
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7534034637761847297 -->
<!-- type: job -->

> **January 4, 2027** application deadline, 11:00 pm Pacific time

**The Allen Institute for AI (Ai2) is hiring research interns for its climate modeling team in Seattle.** The internship runs for 12 weeks in summer 2027 and is on site. Applicants must be enrolled in a PhD program and need experience with Python, git and machine learning. The team also says that some familiarity with Earth system or fluid modeling is ideal.

The listing gives pay at an annual rate of $140,000 for PhD students. Applications close about a week after this issue, so anyone interested should apply soon.

[Job listing](https://job-boards.greenhouse.io/thealleninstitute/jobs/8404052) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7534034637761847297)

### 12. ERA5 Data Downloader v2 clips climate data in the browser
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7540998861520125952 -->
<!-- type: tool -->

**The developer of ERA5 Data Downloader released version 2, a free website for getting ERA5 climate reanalysis data without writing a script.** You draw a study area or upload a boundary, and the site clips the NetCDF files to it. It previews the grid, the available dates and the download size first.

It offers hourly ERA5 and daily ERA5 statistics at 0.25°, and hourly and monthly mean ERA5-Land at 0.10°. Hourly ERA5 can come from Google's ARCO-ERA5 archive, which skips the queue at the Copernicus Climate Data Store and needs no access token. Hourly ERA5-Land still comes from Copernicus.

[ERA5 Data Downloader](https://era5downloader.org/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7540998861520125952)

### 13. Soil drains far more slowly than it wets
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541082345014231041 -->
<!-- doi: 10.1002/vzj2.70178 -->
<!-- type: paper -->

> **~3 orders of magnitude** how much longer drainage can take than infiltration

**Sami Miaari and colleagues from Forschungszentrum Jülich published a paper in *Vadose Zone Journal* (2026) on how long soil takes to wet and to drain above a water table.**

**Summary.** Land and climate models need to know how fast soil above the water table responds to rain and then dries. Those times depend on soil type, water table depth and rain rate, and running a full simulation for every case is slow. The authors looked for simple rules that cover all of them.

They simulated single columns of uniform soil with ParFlow, a model of water flow in soil. The water table was fixed between 1 and 10 m deep. Water entered at a constant rate low enough to avoid ponding until the column stopped changing, and then drained. The authors combined the variables into dimensionless groups and fitted simple power laws.

**Findings.** One law describes how long infiltration takes to settle, with an R² of 0.86. In dimensionless terms, a water table ten times deeper takes about four times longer.

Drainage needed three laws, each with different inputs. Their R² values were 0.86, 0.90 and 0.95. The best one builds on an older analytical solution for flow in unsaturated soil.

The gap between wetting and drying is the most practical result. Drainage can take up to about three orders of magnitude longer than infiltration. As soil dries it conducts water less and less well, so the last part of drainage is very slow. A deeper water table lengthens it further. How fast the soil was wetted also affects how long it takes to drain, so the soil keeps some memory of the rain that came before.

The authors suggest using the laws as a rule of thumb for how strongly rain, soil and water table depth affect response time. They also see uses in studies of groundwater recharge and drought.

**Caveat.** These are simulations only. The columns have no layers, large pores, roots, evaporation or sideways flow, and wetting and drying follow the same curve, unlike in many real soils. The fits are weakest at very low infiltration rates.

![Scatter plot of the ratio of drainage time to infiltration time for water tables from 1 to 10 m deep, colored by soil conductivity](figures/13-fig8.png)

*Figure 8 from Miaari et al. (2026). The vertical axis shows how many times longer drainage takes than infiltration. More conductive soils (dark red) reach the highest ratios. License: CC BY.*

[Paper](https://doi.org/10.1002/vzj2.70178) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541082345014231041)

### 14. TACC offers graduate students a paid summer building science websites
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7535767246397386752 -->
<!-- type: job -->

> **$6,300** stipend for nine weeks, plus travel, meals and housing

**The Texas Advanced Computing Center is taking applications for its SGX3 summer internship.** Graduate students in computer science, engineering or a related field will build software for science gateways, the websites that let researchers use supercomputers without the command line. Interns join the center's Advanced Computing Interfaces group.

The internship is full time in Austin from June 1 to August 3, 2027. It pays $6,300 and also covers travel, a meal card and campus housing. The program page could not be opened automatically, so these details come from the post, which gives no deadline. Check the page before planning around it.

[Program page](https://tacc.utexas.edu/about/internships/sgx3-summer-program/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7535767246397386752)

### 15. GOLAM maps where soil moisture drives evaporation, corrected for satellite noise
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541196750011760642 -->
<!-- doi: 10.1038/s41597-026-07519-2 -->
<!-- type: data -->

> **About 60%** of land where any two products agree on the soil moisture regime

**Nazanin Tavakoli and Paul Dirmeyer from George Mason University published a paper in *Scientific Data* (2026) describing GOLAM, a global dataset on how soil moisture and evaporation affect each other.** The post notes that GEWEX Quarterly has now featured it.

**Summary.** In dry places, wetter soil means more evaporation. In wet places, sunlight sets the limit and soil moisture hardly matters. Weather and climate models need to get this link right, but the flux towers that measure it are too sparse to check a global model. Satellites cover the globe, but their random errors distort the link.

The authors combined three soil moisture products (SMAP, ESA CCI and SoMo.ml) with three evaporation products (GLEAM, CAMELE and FLUXCOM). They estimated the random error in soil moisture and removed its effect. GOLAM gives the corrected correlations, a coupling index, soil moisture memory (how long a wet or dry anomaly lasts) and the soil moisture levels where the regime changes. Grids are 0.25°, with some at 0.1°.

**Findings.** The broad picture holds whichever products are used. Most of the nine correlation maps match each other with rank correlations above 0.70. The choice of soil moisture product causes most of the remaining spread, so the authors see soil moisture error as the main limit. For the coupling index, the evaporation product matters more.

Any two of the three soil moisture products assign the same set of regimes to about 60% of land. Disagreement gathers in transition zones such as the central US and the Sahel.

Agreement with AmeriFlux tower sites depends on the evaporation product:

- **Best:** SMAP with GLEAM matched 82.6% of sites, and SoMo.ml with CAMELE matched 82.1%.
- **Worst:** combinations with FLUXCOM matched only 22 to 39%.

Soil moisture memory is the least certain part. Even the closest pair of products was only 26% of the way from random to perfect agreement.

**Caveat.** The correction handles random error, not systematic bias. The regime thresholds come with quality flags but no uncertainty ranges, because computing those globally was too costly.

![World map of energy-limited regions in blue and water-limited regions in red, with darker shades where products agree more](figures/15-fig5.png)

*Figure 5 from Tavakoli and Dirmeyer (2026). Dark red marks places where the nine product pairs agree most that soil moisture limits evaporation. Dark blue marks strong agreement that energy does. License: CC BY.*

[Paper](https://doi.org/10.1038/s41597-026-07519-2) · [GEWEX Quarterly](https://www.gewex.org/gewex-content/uploads/2026/12/Q42026.pdf) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541196750011760642)

### 16. Hydrology courses share a core but rarely teach human impacts
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541258309169942528 -->
<!-- doi: 10.1029/2025wr041736 -->
<!-- type: paper -->

> **14%** of 43 hydrology syllabi list climate change as a topic

**Christa Kelleher from Lafayette College and colleagues published a paper in *Water Resources Research* (2026) on what university hydrology courses teach.**

**Summary.** Hydrology is taught in engineering, geology, geography and environmental science departments, and no common curriculum ties them together. The authors wanted to know what students are taught, and whether courses reflect how people now change the water cycle.

They collected 43 syllabi between August 2023 and December 2024: 39 from the United States, three from Canada and one from elsewhere. They recorded course titles, textbooks, grading, learning objectives and topics. They sorted the objectives by the type of thinking they ask for, from remembering facts to creating something new. They also compared the topics with the US Geological Survey's current water cycle diagram, which includes human water use.

**Findings.** The physical core is widely shared. Precipitation appears in 86% of syllabi, groundwater in 74%, evapotranspiration in 70% and soil water in 65%. Beyond that, courses diverge: 44 of the 98 topics appear in only one syllabus.

People are mostly missing. Human impacts and urban hydrology each appear in 16% of syllabi, climate change in 14% and reservoirs in 12%. Modeling appears in 30%.

Other patterns:

- **Titles and textbooks:** there were 24 different course titles and 17 textbooks. Dingman's was the most common, in nine syllabi, and only one book was free and open.
- **Grading:** about half the courses (21) spread marks across several types of work. Eight relied mainly on exams, eight on assignments and five on projects.
- **Objectives:** 71% of the thinking objectives were at the lower levels, such as understanding and applying. Of 38 syllabi with objectives, 13 asked students to create something.

The authors make nine recommendations. They include an open textbook that is updated over time, a shared library of teaching material, common learning objectives, and more coding and modeling. The journal has also published a comment on the paper and the authors' reply.

**Caveat.** The sample is small and almost entirely North American. A syllabus lists planned topics, not how much time each one gets or how it is taught.

![Table of the most common syllabus topics beside a drawing of the water cycle, with topics common in syllabi in yellow and less common ones in gray](figures/16-fig4.png)

*Figure 4 from Kelleher et al. (2026). Gray labels, including reservoirs, urban runoff and water use, are in the US Geological Survey diagram but not among the most common syllabus topics. License: CC BY-NC.*

[Paper](https://doi.org/10.1029/2025wr041736) · [Comment](https://doi.org/10.1029/2026wr044046) · [Reply](https://doi.org/10.1029/2026wr044873) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541258309169942528)

### 17. Flat flood models overestimate water levels in winding rivers
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541237572111417345 -->
<!-- doi: 10.1029/2026wr043441 -->
<!-- type: paper -->

> **1.16 m** largest overestimate of river level by the 2D model

**Riku Kubota and colleagues from Tokyo University of Science published a paper in *Water Resources Research* (2026) on when flood simulations need the third dimension.**

**Summary.** Most flood models are two-dimensional (2D): they average velocity over depth. That is fast, but it misses the corkscrew currents that form in river bends and where a channel meets its floodplain. Full 3D models capture them but are slow.

The authors improved a hybrid model called Hy2-3D. It runs a quick 2D calculation at every step and a 3D one only now and then. The longer the gap between 3D steps, the faster the run. They tested it on a laboratory channel with bends and floodplains. They then applied it to a stretch of about 5 km of Japan's Kuma River during the July 2020 flood, and compared it with a 2D-only run.

**Findings.** The 2D run gave higher water almost everywhere. The gap reached 1.16 m as the river was rising. At 8:00 that morning, the 2D run had already flooded 1.12 km², against 0.65 km² in 3D. By the peak, the difference had narrowed.

Velocity differed in the other direction. Compared with 2D, the 3D run was about 16.5% faster in the river channel and 37.5% slower on the flooded land. Corkscrew currents explain part of this, because they move momentum between the channel and the floodplain. The two runs also treated drag from bridges differently, which added to the water level gap. The authors conclude that 2D models may understate erosion and levee risk in the channel and overstate damage in flooded areas.

The hybrid approach saved a lot of time. With 3D steps 10 times longer than 2D steps, the run was 7.4 times faster and velocity errors stayed at or below 2.0% at the two points checked. With steps 500 times longer, the error reached 14.7% and the model missed a reversal of the corkscrew current at the peak. For this flood, the authors recommend a ratio of 10 to 20.

**Caveat.** The best ratio depends on the river, and this one is steep and rose fast. More rivers and floods are needed before setting general guidance. The model does not yet include erosion or sediment.

![Maps of water level in a bend of the Kuma River from 3D and 2D simulations and their difference, during the rise and at the peak](figures/17-fig13.png)

*Figure 13 from Kubota et al. (2026). Blue in the right column shows where the 2D run is higher than the 3D run. The gap is largest on flooded land while the river is rising (a). License: CC BY.*

[Paper](https://doi.org/10.1029/2026wr043441) · [Code](https://doi.org/10.5281/zenodo.23036391) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541237572111417345)

### 18. A lattice Boltzmann model reproduces flow through rigid channel plants
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541373663670050816 -->
<!-- doi: 10.1002/eco.70315 -->
<!-- type: paper -->

> **0.993–0.998** NSE between simulated and measured velocity profiles for emergent plants

**Pritam Kumar from Tsinghua University and colleagues published a paper in *Ecohydrology* (2026) on simulating water velocity in channels with plants.**

**Summary.** Plants slow water, trap sediment and change water quality, so river managers need to know how velocity varies with depth around them. Laboratory flumes can measure this, but they simplify real vegetation. Computer models can cover more cases if they handle many stems well.

The authors used the lattice Boltzmann method, which follows groups of fluid particles moving on a grid instead of solving the usual flow equations directly. It copes well with irregular shapes. Their version works in two dimensions and adds plants as a drag force that depends on stem density.

They tested two cases. For plants that rise above the water, they ran an experiment in a flume 13 m long and 0.9 m wide, with 8 mm rigid stems and water 20 cm deep. They measured velocity at nine points. For plants fully under water, they used published data from an experiment with two stem sizes and densities.

**Findings.** The model matched the measured profiles closely. Across the nine points with emergent plants, R² ranged from 0.9989 to 0.9998 and NSE from 0.993 to 0.998. For submerged plants, R² was slightly lower, at 0.988 upstream and 0.985 downstream.

The simulated flow behaves as expected. With emergent plants, water is slow near the bed and speeds up toward the surface. With submerged plants, there are two layers: slow water among the stems and faster water above, with strong mixing where they meet.

The measurements add a detail. Near the bank, profiles were almost the same along the channel. At the centerline they differed, because fast water from the plant-free zone mixed sideways into the slow water behind the stems.

The main weakness is above submerged plants, where the model gives velocities that are too low. The authors say it does not fully resolve the fine turbulence there. They add that acoustic instruments are also less reliable near stems.

**Caveat.** The tests cover rigid stems in straight laboratory flumes. The authors call for field tests across plant types, densities and channel shapes. They also plan to add pollutant transport.

The paper has no open license for reuse, so no figure is shown here. Open Figure 7 to compare measured and simulated velocity with submerged plants.

[Paper](https://doi.org/10.1002/eco.70315) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541373663670050816)

## Keep up this week

### 19. A long video explains how large language models work
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7295763479796281346 -->
<!-- type: news -->

**Om Nalinde recommended a video that explains large language models to a general audience.** The post does not name it, but the topics match Andrej Karpathy's "Deep Dive into LLMs like ChatGPT", which is linked below.

The post lists what the video covers: how a model is first trained on text, how it is then tuned to act as an assistant, why it makes things up, and how reinforcement learning improves its reasoning. Examples include Llama 3.1, DeepSeek-R1 and AlphaGo. It suits anyone who uses these tools and wants to know what happens underneath. The saved post dates from early 2025, so newer models are not covered.

[Video](https://www.youtube.com/watch?v=7xTGNNLPyMI) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7295763479796281346)

### 20. A popular AI calibration method barely improved a land model
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7299851213431275520 -->
<!-- doi: 10.1029/2024gl112893 -->
<!-- type: paper -->

> **0.10 to 0.092** soil moisture error (m³/m³) before and after AI calibration

**Shahryar Ahmad and colleagues from NASA Goddard Space Flight Center published a paper in *Geophysical Research Letters* (2025) on the limits of calibrating a land model with machine learning.**

**Summary.** Land models have many soil and plant parameters that are hard to measure. A method called differentiable parameter learning promises to set them quickly over large areas. It trains a neural network to copy the land model, then uses the copy to search for the best parameters. An influential earlier study reported good results, but it also let the method learn two extra numbers that simply rescale and shift the output.

The authors asked how much of the success came from those two extra numbers. They applied the method to the Noah-MP land model over the contiguous United States at 1° resolution, without the extra numbers, and calibrated it to surface soil moisture from NASA's SMAP satellite. They compared it with a genetic algorithm, an older search method that treats each grid cell separately.

**Findings.** The neural network copied Noah-MP well, with a correlation of 0.91. But when the new parameters went back into the real model, the average error barely moved, from 0.10 to 0.092 m³/m³. Soil moisture improved in some wet areas such as Florida, and was too high across the dry West.

Two reasons stand out:

- **The extra numbers do the work.** When they are included, the method learns them first and leaves the physical parameters almost untouched. Those numbers are not part of the land model, so the gain does not carry over.
- **One target for the whole country is too blunt.** The method minimizes one overall error, which pulls results toward the average. Calibrating the West on its own cut error there by 18% and bias by 48%. In the East, separate calibration made both slightly worse.

The genetic algorithm gave lower errors, because it fits each cell separately. The learning method was about 540 times faster. The authors conclude that enthusiasm for it "might be overstated" and that its results do not transfer to every model.

**Caveat.** This is one land model, one variable and a coarse grid. Many SMAP readings in the Southeast, Northwest and eastern Canada were flagged as low quality.

![Maps of soil moisture bias in the western and eastern US before and after calibration, with bar charts of average bias and error](figures/20-fig4.png)

*Figure 4 from Ahmad et al. (2025). In the West (top), national calibration (yellow bars) is slightly worse than no calibration (gray), while calibrating the West alone (blue) helps. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1029/2024gl112893) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7299851213431275520)

### 21. Southeastern reservoirs may have room to store more water
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7299830258948579329 -->
<!-- doi: 10.1029/2024ef005176 -->
<!-- type: paper -->

> **14 of 16** reservoirs contained the largest observed floods with flood space half full

**J. R. Levey and A. Sankarasubramanian from North Carolina State University published a paper in *Earth's Future* (2025) on using spare flood storage to ease water shortages.**

**Summary.** Large reservoirs set aside a lower layer of water for supply, called the conservation pool, and keep space above it empty to catch floods. Those limits were mostly set 50 to 100 years ago. Since then, demand has grown in the southeastern United States.

The authors studied 16 large reservoirs run by the US Army Corps of Engineers and the Tennessee Valley Authority. They first looked at how full the reservoirs have been. They then simulated the largest 6-day floods in each season, both observed and statistically generated up to the 100-year flood. Each run began from one of four levels, from the top of the conservation pool to flood space already half full.

**Findings.** Many reservoirs are running low. Average monthly storage is falling significantly in 10 of the 16, and nine have mostly been below the top of their conservation pool. Flood space has rarely or never been exceeded.

In the simulations, most reservoirs coped:

- **Observed floods, starting with flood space empty:** only Guntersville, a run-of-river dam with little flood space, overflowed its flood pool.
- **Observed floods, starting half full:** Guntersville did so again, and Barkley did in winter.
- **100-year floods:** Wolf Creek joined them.

The authors then asked what a second flood would do. Starting from an empty flood pool, added risk was small nearly everywhere. Starting higher, it depended on design. Reservoirs with large flood space relative to supply, such as Falls Lake, Jordan, Fontana, Douglas and Enid, added little risk. Figure 6 shows added risk of about 0.5 at many of the others. Risk was highest from January to March.

The authors see potential to hold more water in some flood pools. Better storm forecasts could help, because managers could release water several days ahead of a hurricane.

**Caveat.** A more extreme flood (about a 500-year event) exceeded the flood pool far more often. The analysis leaves out extra emergency storage above the flood pool, which makes some results cautious. Changing the official limits needs approval from Congress.

![Heat maps of added flood risk for 16 reservoirs in four seasons under four starting storage levels](figures/21-fig6.png)

*Figure 6 from Levey and Sankarasubramanian (2025). Pale rows such as Enid and Jordan can hold extra water with little added risk. Gray cells mean the flood pool had already been exceeded. License: CC BY.*

[Paper](https://doi.org/10.1029/2024ef005176) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7299830258948579329)

### 22. Floods and extreme winds strike Great Britain together more than assumed
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7299808098880241664 -->
<!-- doi: 10.1002/joc.8763 -->
<!-- type: paper -->

> **2–4 times** more joint flood and wind episodes than if they were unrelated

**John Hillier from Loughborough University and colleagues published a paper in the *International Journal of Climatology* (2025) on floods and extreme winds that occur together in Great Britain.**

**Summary.** Insurers and operators of railways and power networks usually assess flood risk and wind risk separately. If the two tend to arrive together, the combined losses will be larger than expected.

The authors used the UK Climate Projections at 12 km resolution, for 1981 to 1999 and for 2061 to 2079 under a very high emissions scenario. They built a set of 3,427 winter wind events and matched it with an existing set of high river flows. They grouped events into episodes lasting from 1 to 180 days, then compared the number of joint episodes with what chance alone would give. They also examined the jet stream, the band of strong winds that steers Atlantic storms.

**Findings.** Joint episodes are two to four times more common than chance would give. The effect is strongest for the most severe events and for short windows of a few days. Assuming independence therefore misjudges the worst storms most.

Joint extremes become about twice as frequent in the future. A severe 3-day episode that came about once in 45 years in 1981 to 1999 comes about once in 22 years in 2061 to 2079.

Two changes explain this:

- **A wetter winter:** warmer air brings more high flows. Wind then becomes the missing ingredient for a joint event, where today it is flooding.
- **A shifted jet stream:** in midwinter the jet becomes stronger and is squeezed into a band farther south, around 45 to 50° N. Severe weather becomes more concentrated in December to February, when it can overlap.

For episodes of about three weeks, seasonal timing nearly explains the increase. For 3-day episodes it does not, and the change in the jet is needed as well. The typical future midwinter jet looks like the one behind damaging combined storms today.

**Caveat.** The results come from one set of climate simulations under one high scenario. The most severe group is small, with only five episodes in the earlier period and ten in the later one. The authors call for higher-resolution data from several climate models.

![Four line charts of how much more often joint flood and wind episodes occur than by chance, and their return periods, for present and future](figures/22-fig5.png)

*Figure 5 from Hillier et al. (2025). In the top panels, dark red lines above 1 mean joint episodes are more common than chance. The effect fades as the time window lengthens. License: CC BY.*

[Paper](https://doi.org/10.1002/joc.8763) · [Event data](https://zenodo.org/records/14282051) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7299808098880241664)

### 23. German researchers shared drought forecasting tools with Turkish delegates
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300416849953935360 -->
<!-- type: event -->

**The Helmholtz Centre for Environmental Research (UFZ) hosted a Turkish delegation to discuss drought monitoring and forecasting.** This visit took place in early 2025. Andreas Marx presented the German Drought Monitor. Husain Najafi showed drought outlooks several weeks ahead from the mHM hydrological model, and flood maps for the 2021 Ahr flood. Bernd Klauer presented a model linking water and the economy in Jordan.

The German Drought Monitor is the part you can use now. It is free online, updates every night and shows soil drought in five classes on a 4 km grid. It draws on about 2,500 weather stations.

[German Drought Monitor](https://www.ufz.de/index.php?en=37937) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300416849953935360)

### 24. Most damaging US coastal floods have more than one cause
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300252396583088128 -->
<!-- doi: 10.1038/s44304-025-00076-5 -->
<!-- type: paper -->

> **About 80%** of 5,506 recorded coastal floods had two or more extreme drivers

**Javed Ali from the University of Central Florida and colleagues published a paper in *npj Natural Hazards* (2025) on what caused past floods along the US East and Gulf coasts and what they cost.**

**Summary.** A flood is called compound when several causes, such as heavy rain, a full river and a storm surge, act together. Earlier studies mostly estimated how likely such combinations are, often for pairs chosen in advance. Few checked which past damaging floods were compound.

The authors started from the damage. They took 5,506 floods recorded in the SHELDUS loss database for 203 coastal counties from 1980 to 2018. For each one they checked five drivers: rainfall, river discharge, soil moisture the day before, storm surge and wave height. A flood counted as compound if at least two of them were above their 95th percentile.

**Findings.** About 80% of the floods were compound. By state, the average share ranged from 59.5% in Georgia to 89% in Mississippi. In 168 of the 203 counties it was above 70%.

Water from the land side dominated. Rainfall was extreme in 91% of compound floods, river discharge in 85% and soil moisture in 83%. Storm surge and waves varied much more. They mattered most between North Carolina and Maine, where they were involved in 60 to 90% of compound events.

Compound floods also cost more:

- **Share of losses:** they caused over 80% of property damage in 92% of counties, and over 80% of crop damage in 81% of counties.
- **Typical event:** in the 161 counties where compound floods had the higher median property loss, it was on average about 27 times that of other floods. For crops, the average ratio was about 76.

Disasters such as Katrina and Sandy dominate total losses, which is why the authors also compared medians. In 42 counties the pattern was reversed for property, partly because few events were recorded there.

**Caveat.** The driver data come from models and reanalysis, which can miss local extremes, and losses are known only by county. A stricter 99th percentile threshold gave fewer compound floods but the same overall conclusions.

![Map of US coastal counties colored by the share of floods that were compound, with a bar chart of state averages](figures/24-fig1.png)

*Figure 1 from Ali et al. (2025). Darker counties had a larger share of compound floods. Mississippi and Virginia rank highest and Georgia lowest. License: CC BY.*

[Paper](https://doi.org/10.1038/s44304-025-00076-5) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300252396583088128)

### 25. Hydrologists call for updating decades-old design methods
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300168358543388672 -->
<!-- doi: 10.1080/02626667.2024.2436634 -->
<!-- type: paper -->

> **135** members from six continents in the new design working group

**Svenja Fischer from Wageningen University and colleagues published an opinion paper in *Hydrological Sciences Journal* (2025) on why engineering practice still relies on old hydrology.**

**Summary.** Hydrological design turns data on rain and rivers into numbers engineers can build to, such as the flood a dam must survive. In Germany and Spain, for example, a large dam is designed for a flood with a 10,000-year return period. That equals a 1% chance of failure over 100 years.

The paper introduces a working group on design within the HELPING decade, a ten-year program of the International Association of Hydrological Sciences. It uses two examples, flood protection and groundwater management, to show how methods developed. It then lists what holds progress back and what the group plans to do. It presents no new data or experiments.

**Findings.** The authors argue that much routine work still uses procedures standardized more than 50 years ago. The rational formula, which estimates peak flow from rain intensity and catchment area, dates from the 1800s. It made sense when data and computing power were scarce. It persists although better options exist.

One such option is continuous simulation. It generates long rainfall series and runs them through a model, so nobody has to choose a single "design storm". The authors think these tools are ready, and that habit is part of what holds them back. Practitioners also lack easy software, and ready-made maps of rainfall parameters exist mainly for the older approach.

They see three groups of problems:

- **Data:** records are short, incomplete or missing.
- **Models:** it is hard to choose and test one, and detailed models can give a false sense of accuracy.
- **Communication:** research is hard for practitioners to reach and understand, and uncertainty is often ignored.

Their main advice is to use several methods and give a range, not one number. The aim is to combine established methods with newer ones, not to discard them. The group plans a survey of practitioners, workshops, training schools and online courses, and says anyone can join during the decade.

**Caveat.** This is an opinion paper written to start a discussion. It sets out an agenda and does not test which methods work better.

The paper is free to read but has no license for reuse, so no figure is shown here. Open Figure 1 for the different scales of hydrological design.

[Paper](https://doi.org/10.1080/02626667.2024.2436634) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300168358543388672)

### 26. Student travel support for the 2025 soil moisture workshop has closed
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300567675255074816 -->
<!-- type: event -->

**Michael Cosh shared a call for student travel support to the 16th National Soil Moisture Workshop, held June 3–5, 2025, in Fort Collins, Colorado.** The deadline, April 11, 2025, has passed. The support was for graduate students living and studying in the United States whose research uses soil moisture data.

The meeting itself recurs. The 2025 theme was making soil moisture science actionable, and a public recap is online. The 2026 workshop took place on June 9–10 in Asheville, North Carolina. Students interested in 2027 can watch the National Integrated Drought Information System website for the next call.

[2025 recap](https://www.drought.gov/news/digging-significance-soil-moisture-2025-national-soil-moisture-workshop-2025-07-03) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300567675255074816)

### 27. Two crop models disagree on yields and on heat stress
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300796493681098752 -->
<!-- doi: 10.1016/j.agwat.2025.109403 -->
<!-- type: paper -->

> **Up to 34%** overestimate of irrigated crop yields by AquaCrop-OS

**Sneha Chevuru and colleagues from Utrecht University published a paper in *Agricultural Water Management* (2025) comparing two crop models across the contiguous United States.**

**Summary.** Forecasts of food and water demand depend on crop models, but models differ in structure and in the settings people feed them. It is often unclear which of the two causes a disagreement.

The authors compared AquaCrop-OS with WOFOST, which they ran inside the global water model PCR-GLOBWB 2. They simulated irrigated maize, soybean, winter wheat and spring wheat from 2001 to 2019. WOFOST was run twice, once with its own settings and once with the same inputs as AquaCrop-OS. That separates the effect of structure from the effect of settings. They checked results against reported yields and irrigation, and looked closely at 2012, a hot and dry year.

**Findings.** All the models did best on maize. For the other crops they drifted apart:

- **AquaCrop-OS** generally gave yields that were too high, by up to about 34%.
- **WOFOST with its own settings** stayed closest to reported averages.
- **WOFOST with shared settings** came out too low for soybean and winter wheat, by about 23%.

The models produced similar amounts of plant matter, so the gap comes mainly from how they turn it into grain. AquaCrop-OS applies a simple ratio, the harvest index. WOFOST divides growth among leaves, stems, roots and grain as the plant develops. AquaCrop-OS also treats winter and spring wheat alike.

Heat separates them too. In WOFOST, warm weather speeds up development, so crops ripen early and yield less. With shared settings, its average maize yield fell from 9,410 kg/ha to 7,768 kg/ha in 2012. The authors conclude that AquaCrop-OS is much less sensitive to temperature, because heat does not shorten its growing season. Their table is less clear-cut: average maize yield in AquaCrop-OS also fell in 2012, from 10,800 to 9,354 kg/ha.

Water use also depended on settings. In 2012, WOFOST maize used more water than average with its own settings and less with the shared ones. Both models tended to underestimate reported irrigation withdrawals.

**Caveat.** The reported data were not detailed enough to show which model responds to heat most realistically. The authors call for field experiments during droughts and heat waves, and note that they compared only two models.

![Line charts of reported and simulated yields for four crops from 2001 to 2019, above bar charts of the same by state](figures/27-fig1.png)

*Figure 1 from Chevuru et al. (2025). Reported yields are green. AquaCrop (light blue) tracks maize well but sits far above the reports for wheat. License: CC BY.*

[Paper](https://doi.org/10.1016/j.agwat.2025.109403) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300796493681098752)

### 28. Elsevier offers free short courses on writing and publishing papers
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300869807829090305 -->
<!-- type: tool -->

**Elsevier runs Researcher Academy, a free online learning site for people who write and review papers.** The post picks out ten short videos. They include how to write a literature review (60 minutes), find a research gap (12 minutes), write an abstract (40 minutes), secure funding (60 minutes), write a cover letter (8 minutes) and answer reviewers (37 minutes). Two more cover using generative AI in research and publishers' rules about it.

Registration is free and gives unlimited access. The courses suit students preparing a first paper. The list was posted in early 2025, so check the AI policy video against current journal rules.

[Researcher Academy](https://researcheracademy.elsevier.com/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300869807829090305)
