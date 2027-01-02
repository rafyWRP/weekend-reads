# Weekend Reads - Hydrology, AI, and Science: Sunday, January 3, 2027

51 min read

## New This Week

### 1. RivRetrieve now reaches 52 river data providers in 34 countries
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541823939954651136 -->
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544786590930214912 -->
<!-- type: data -->

> **108,000+** river gauges available through one Python package

**The RivRetrieve team, which includes Frederik Kratzert, Simon Moulds and Thiago Nascimento, released two updates over the holidays.** RivRetrieve is a free Python package that downloads river discharge, water level and water temperature directly from national and regional agencies, with the same commands and units for all of them.

Version 0.3.2 added 14 providers, including Iceland, Israel, Latvia, Spain and Sweden, and gave station details one consistent layout. Version 0.4.0 followed at New Year with nine more in Belgium, Germany, Italy and South Africa.

The package records where each download came from but does not judge data quality, so that check is still yours. Some providers, such as Brazil's national agency, need login details. It requires Python 3.13 or later.

[Code](https://github.com/RivRetrieve/RivRetrieve) · [Docs](https://rivretrieve.github.io/) · [Archive](https://doi.org/10.5281/zenodo.25577404) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541823939954651136) · [LinkedIn post 2](https://www.linkedin.com/feed/update/urn:li:activity:7544786590930214912)

### 2. Tracking water through the river network improves Swiss discharge predictions
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541965868126294016 -->
<!-- doi: 10.1029/2025wr042915 -->
<!-- type: paper -->

> **0.42 to 0.60** rise in median KGE in unseen catchments, from lumped LSTM to routed model

**Basil Kraft and colleagues, from ETH Zurich and other Swiss institutions, published a paper in *Water Resources Research* (2026) on a deep learning model that simulates runoff and routes it downstream.**

**Summary.** Most LSTM streamflow models are lumped: they average a catchment's inputs and predict flow at one outlet. They cannot show where the water comes from.

The authors built DROP (Deep Runoff Prediction and Propagation) for more than 22,000 drainage units in and around Switzerland, mostly about 2 km² each. An LSTM predicts daily runoff in each unit, a simple formula removes evaporation from open water, and a routing module decides how much water each unit holds back. They trained it on 1992 to 2023 data from a network of 273 gauges. Testing used either randomly held-out gauges or the entirely unseen Rhone catchment.

**Findings.** DROP beat the lumped LSTM in both tests.

- **Random gauges:** median KGE was 0.62 for the lumped model, 0.72 for DROP without routing delays and 0.75 with them.
- **Unseen catchment:** the scores were 0.42, 0.57 and 0.60 in the same order.

Most of the gain came with splitting catchments into units, and routing added a smaller step. Routing mainly improved the timing of flow. Its benefit was uneven: KGE rose for the smallest and medium catchments only, and bias was 2 to 3% worse on average.

The model learned high retention in most lakes and low retention in rivers. It can also trace a flood to its sources. For the August 2007 Aare flood, it attributed 39% of the peak to runoff from the previous three days and 35% to the day itself.

**Caveat.** DROP was pre-trained on simulations from a process-based model and the lumped LSTM was not, so part of its lead may come from that. The learned retention is not unique, and looks implausibly low for Lago Maggiore.

![Cumulative distribution curves of KGE across gauges for three models under random and catchment splits](figures/02-fig4.png)

*Figure 4 from Kraft et al. (2026). Dashed lines mark the medians; the lumped model (blue) is lowest in both tests. License: CC BY.*

[Paper](https://doi.org/10.1029/2025wr042915) · [Code](https://github.com/bask0/drop-ch) · [Data](https://doi.org/10.3929/ethz-c-000808810) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541965868126294016)

### 3. A constant specific yield runs high for shallow water tables
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542293168176660480 -->
<!-- doi: 10.3390/hydrology0004766279 -->
<!-- type: paper -->

> **59%** median excess of a constant specific yield over the equilibrium value at 0.5 m depth

**F. Antonio Horta-Rangel and colleagues from the Universidad de Guanajuato published a paper in *Hydrology* (2026) on estimating specific yield from soil water retention data.**

**Summary.** Specific yield converts a water table change into a volume of water. In the water table fluctuation method, any relative error in it passes straight into the recharge estimate. Many studies use one value per material, but a shallow water table releases less water because the land surface cuts off the moisture profile above it.

The authors asked how much the estimate depends on the calculation. They used 190 laboratory drying curves from 35 sources in the UNSODA soil database. For each, they calculated the water released when the water table falls 0.2 m, starting from depths of 0.05 to 2 m. They assumed uniform soil at equilibrium. They then compared this with a common constant: the wettest measured water content minus the content at 33 kPa suction.

**Findings.** The constant cannot be smaller than the equilibrium value at these depths, so the result is the size of the gap. The median excess was 136% at 0.25 m, 59% at 0.5 m and 24% at 1 m. At 0.5 m it ranged from 37% in coarse soils to 108% in fine soils. A constant based on 10 kPa was closer at shallow depth but fell 15% below the equilibrium value at 2 m.

The choice of curve mattered too. At 1 m, three standard retention functions (van Genuchten, Brooks-Corey and Kosugi) differed by a median of 11%. Fixing the saturated water content at the wettest observation cut that to 6%.

The measurements alone, with no assumed curve shape, left a range 14.8% wide at 1 m. Allowing for errors of ±0.01 m³/m³ widened it to 33.0%. A good fit to the whole curve did not guarantee a value inside the range.

**Caveat.** These are differences between calculation choices, not measured recharge errors. Field drainage, rising water tables and layered soils were not tested.

![Two line charts of specific yield and its ratio to the constant value against water table depth, by soil texture group](figures/03-fig3.png)

*Figure 3 from Horta-Rangel et al. (2026). In panel b, a ratio of 1 means the constant matches the equilibrium value. License: CC BY.*

[Paper](https://doi.org/10.3390/hydrology0004766279) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542293168176660480)

### 4. Short study reaches give unstable fish habitat estimates on the Tagus
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542310434540830720 -->
<!-- doi: 10.3390/w0004747217 -->
<!-- type: paper -->

> **11.2 to 17.4** percentage-point standard deviation between 50 m windows, against 5.5 to 9.0 at 2,000 m

**Sandro Andrés and colleagues, from the Universidad Politécnica de Madrid and the Universidad de Lleida, published a paper in *Water* (2026) on how reach length affects habitat-based environmental flow studies.**

**Summary.** Environmental flows are often checked by simulating how much suitable fish habitat a river offers at different discharges. The simulated reach is usually short and assumed to represent a much longer river. In the current Tagus basin plan, the 32 modelled reaches averaged about 237 m.

The authors tested that assumption on two reaches of the Tagus in Spain, 20.3 and 23.8 km long. A two-dimensional hydraulic model with 1 m cells gave depth and velocity at eight discharges from 6 to 15 m³/s. They converted these into habitat for ten combinations of fish species and life stage. They then repeated the calculation in windows of 50 to 2,000 m centered on 1,574 points along the river.

**Findings.** The key indicator was habitat for the most limited species or life stage, as a percentage of its maximum. In the Aranjuez reach, its standard deviation between 50 m windows was 11.2 to 17.4 percentage points, depending on discharge. At 2,000 m it was 5.5 to 9.0 points.

Short windows could also shift the average. At 15 m³/s, the mean was 55.6% for 50 m windows and 66.9% for the full reach.

For most species and places, habitat varied more along the river at one discharge than it did with discharge at one place. Hydraulic and habitat conditions stayed correlated over roughly 200 to 500 m. The authors estimate that pinning down the mean to within ±5% would take about 32 separate 50 m sections on average, or 10 sections of 2,000 m.

**Caveat.** Habitat here means depth and velocity only. Riverbed material and shelter were not available, and the results cover two reaches of one regulated river.

![Cumulative probability curves of minimum habitat availability for six window lengths at eight discharges in two Tagus reaches](figures/04-fig13.png)

*Figure 13 from Andrés et al. (2026). Steeper curves mean less spread between locations; longer windows are generally steeper. License: CC BY.*

[Paper](https://doi.org/10.3390/w0004747217) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542310434540830720)

### 5. A hydrologist on listening to yourself in noisy times
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542710842153291776 -->
<!-- doi: 10.1029/2026cn000324 -->
<!-- type: news -->
<!-- no-figure: a two-page essay with no figures -->

**Li Li from Pennsylvania State University published a two-page opinion piece in *Perspectives of Earth and Space Scientists* (2026) called "Listening, in Times of Noise".** It looks back at three choices made against advice: staying with science and math in high school, leaving home for graduate school in the United States, and moving from experiments to computational work. Each time, Li followed what felt exciting.

The second half turns to science today, when evidence is dismissed and experts are doubted. Li points to Galileo, Lise Meitner and Rachel Carson as people who trusted what they had observed. The closing message is that listening, to ourselves and to one another, is now a shared responsibility.

[Essay](https://doi.org/10.1029/2026CN000324) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542710842153291776)

### 6. Inferred groundwater networks stay correlated six times farther than streams
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539058108170661888 -->
<!-- doi: 10.5194/egusphere-2026-7875 -->
<!-- type: paper -->

> **0.82 km** correlation length of the groundwater networks, against 0.14 km for the surface network

**Massimiliano Schiavo, of the Free University of Bozen-Bolzano, and Erwin Zehe, of the Karlsruhe Institute of Technology, posted a preprint on EGUsphere (2026) comparing the structure of surface and groundwater flow networks.**

**Summary.** River networks have long been explained as systems that organize themselves to spend as little energy as possible. The authors asked whether the same framework can describe groundwater.

They studied a shallow aquifer in the province of Lecco in northern Italy, over an area of about 31 by 25 km with 100 m cells. The surface network came from topography. For groundwater, they generated 2,000 possible versions of the aquifer's bottom surface from 222 boreholes, then traced the steepest downhill path across each one. The resulting networks show where water could preferentially drain. They are not simulated groundwater flow.

**Findings.** By one measure the two systems look alike. The number of cells draining to each point follows a similar power law, with an exponent of 1.65 for the surface and 1.61 for groundwater.

They differ in how that pattern is arranged in space:

- **Correlation length (median):** the drainage pattern stays similar over about 0.82 km in the groundwater networks and 0.14 km at the surface, a ratio of about six.
- **Spatial spectrum:** the exponent is 0.183 for groundwater and 0.251 for the surface. The flatter groundwater spectrum means variability is spread more evenly across scales.

The authors also report that groundwater paths branch more densely and join at shorter intervals. They read the two results together: groundwater paths merge often locally, while the broad shape of the aquifer keeps the pattern coherent over longer distances.

**Caveat.** The groundwater networks depend only on the shape of the aquifer bottom, not on mapped hydraulic conductivity. The authors say they do not establish flow directions or energy loss rates. The spacing between junctions was treated as a theoretical concept and not directly estimated. This is one site, and the preprint is under discussion.

![Scatter plot of spatial correlation against distance for both networks, with an inset box plot of correlation lengths](figures/06-fig5.png)

*Figure 5 from Schiavo and Zehe (2026). The inset shows the longer typical correlation length of the groundwater networks. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/egusphere-2026-7875) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539058108170661888)

### 7. Daily method pinpoints when drought turns to flood
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542690742620626944 -->
<!-- doi: 10.1029/2025wr043094 -->
<!-- type: paper -->

> **22** drought-to-flood transitions identified at one grid cell in China, 1960 to 2023

**Jieru Yan and colleagues, from Hefei University of Technology and Ocean University of China, published a paper in *Water Resources Research* (2026) on identifying abrupt shifts from drought to flood.**

**Summary.** A flood that follows a long drought can do more damage than either event alone. Most studies use monthly data, which hides the date of the change. Existing daily methods say little about the drought or flood itself.

For each day, the authors measure the rainfall deficit built up over the previous 30 to 200 days and estimate how rare it is. They then do the same for total rainfall over the next one to three days. A transition is recorded when both pass a threshold. They applied this to gridded daily rainfall for 1960 to 2023 at 31,550 cells in China.

**Findings.** The authors compared three clear-cut cases with two earlier daily methods. One, which assumes a 44-day memory, missed droughts of 184 and 191 days. The other, which uses 10-day rainfall totals, dated one transition several days early. The new method placed all three at the start of the heavy rain.

At one example cell it found 22 transitions. Four were severe, meaning that the combined return period of drought and flood was at least 10 years. In 2019, a 191-day drought with a return period of only 3.6 years ended in three days of rain with a return period of 95 years.

Across the study area, transitions were more common in the south. The average cell had 27.4 over the 64 years in the northern zone and 86.3 in the tropical south. Severe ones differed much less, at 1.5 and 2.5. In a September 2013 case, the affected cells had been in drought for 126 days on average before one to three days of extreme rain.

**Caveat.** Extreme rainfall stands in for floods, so no river flow was analyzed. There is no systematic uncertainty analysis. The methods and conclusions, like the post, give 120 days as the longest drought window, but the results use up to 200.

![Time series for three periods showing transitions flagged by two existing daily methods and by the new method](figures/07-fig3.png)

*Figure 3 from Yan et al. (2026). The new method (c) gives a date plus drought and flood details, not one index. License: CC BY.*

[Paper](https://doi.org/10.1029/2025wr043094) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542690742620626944)

### 8. Tall buildings can make satellites overstate urban evapotranspiration
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543060542710558720 -->
<!-- doi: 10.1088/1748-9326/aed23d -->
<!-- type: paper -->

> **5 m** mean building height at which a bias in satellite evapotranspiration appears

**Xinxin Sui and colleagues, from the NSF National Center for Atmospheric Research and partner institutions, published a paper in *Environmental Research Letters* (2026) on how building shape affects satellite estimates of evapotranspiration.**

**Summary.** Satellites do not measure evapotranspiration (ET) directly. Algorithms infer it from the surface energy balance, and most were designed for natural land, not cities.

The authors tested one such product, Landsat ET at 30 m resolution, over the 59 km² urban core of Austin, Texas. They used 284 scenes from 2010 to 2020 and compared them with building height and density from airborne laser scanning.

**Findings.** Where mean building height was below 5 m, ET hardly changed with height. In the 8.2% of cells at or above 5 m, estimated ET rose with height, which the authors did not expect. The link was weak in summer (correlation 0.14) and stronger in winter (0.34). Surface temperature fell with height, also more clearly in winter.

Shadows are the likely reason. Shaded ground is cooler, and the algorithm can read that cooling as extra evaporation. Two clues support this:

- **Season:** the effect is stronger in winter, when the sun is lower and shadows are longer.
- **Direction:** in winter, the strongest correlations sat north of the buildings, where shadows fall. Moisture released by the buildings themselves should peak in the same cell.

The authors then left out the taller areas and looked at building density. Below 50% cover, ET rose slightly, but the trend was not statistically significant. Above 50%, it fell by 0.24 mm a day for each additional 10% of cover, in line with less vegetation.

At the same surface temperature and vegetation greenness, dense areas still showed higher ET than less dense ones. The authors think this is mostly an algorithm problem, though heat and moisture from human activity cannot be ruled out.

**Caveat.** There was no ground check, because flux towers are scarce in dense city centers. Temperature and greenness also come from Landsat, so they are not independent evidence. The results cover one city.

![Six scatter plots of evapotranspiration and surface temperature against building height in summer and winter, for low and taller buildings](figures/08-fig1.png)

*Figure 1 from Sui et al. (2026). Above 5 m, estimated ET climbs with building height (b, e) while the surface gets cooler (c, f), most clearly in winter. License: CC BY 4.0.*

[Paper](https://doi.org/10.1088/1748-9326/aed23d) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543060542710558720)

### 9. Pumping outpaces recharge in both climate scenarios for a Mexican aquifer
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543075617458601984 -->
<!-- doi: 10.3390/hydrology0004712000 -->
<!-- type: paper -->

> **0.81 to 0.88 m** simulated average yearly water table decline, 2020 to 2035

**Pablo Pineda-Capacho and colleagues, from the Universidad de Guanajuato and the Universidad de Colima, published a paper in *Hydrology* (2026) on how climate change may affect the Valle de León aquifer in central Mexico.**

**Summary.** The aquifer is heavily overpumped, and its water table lies 50 to 160 m below ground. The authors asked how much changes in recharge could alter its decline by 2035.

They linked two models on the same 90 m grid. TETIS, a distributed hydrological model, simulated how much water percolates below the soil. MODFLOW then simulated groundwater levels, with percolation arriving two years later to allow for the trip down. Future climate came from one global model under a medium (RCP 4.5) and a high (RCP 8.5) emissions pathway, downscaled with neural networks. Pumping stayed at 233.3 million m³ a year in every run.

**Findings.** Water levels fell in both scenarios. Between 2020 and 2035, the average decline was 13.25 m under RCP 4.5, or 0.88 m a year, and 12.22 m under RCP 8.5, or 0.81 m a year. The valley fell most: 22.72 m on average under RCP 4.5, while the mountain units changed by less than 5 m.

The reason is the gap between pumping and recharge. Recharge applied in the groundwater model averaged 128.8 million m³ a year under RCP 4.5 and 137.5 million under RCP 8.5, well below pumping. The high-emissions case declined slightly less because this climate model gave it more rain and percolation.

By 2035 the two scenarios differed by only 1.7 m on average. That is small next to the model's errors, so the authors say they cannot be clearly told apart.

**Caveat.** In validation, simulated levels were on average 73 m below observed ones, so the authors present regional trends and not local predictions. Pumping is not metered, and the assumed rate exceeds the 196.1 million m³ a year in the 2008 census. The study ran no alternative pumping scenario and no baseline with historical climate.

![Three maps of simulated water level decline under two climate scenarios and the small difference between them in 2035](figures/09-fig16.png)

*Figure 16 from Pineda-Capacho et al. (2026). The decline maps (a, b) look nearly the same; panel c shows the small gap between scenarios. License: CC BY.*

[Paper](https://doi.org/10.3390/hydrology0004712000) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543075617458601984)

### 10. SWOT sees small mountain rivers, but needs careful flag filtering
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543104265721114625 -->
<!-- doi: 10.3178/hrl.26-00018 -->
<!-- type: paper -->

> **26% to 70%** rise in the share of readings within 1 m of gauges

**Yingying Liu and colleagues, from the University of Tokyo and Cornell University, published a paper in *Hydrological Research Letters* (2026) on how well the SWOT satellite measures water levels in Japan's small rivers.**

**Summary.** The Surface Water and Ocean Topography (SWOT) mission was designed for rivers wider than about 100 m. Its radar also returns values over narrower channels, but can they be trusted?

The authors compared SWOT's 100 m gridded water levels with about 1,500 river gauges over the year from 31 July 2023. They excluded channels draining less than 100 km², then examined which of the product's quality flags went with large errors.

**Findings.** SWOT reported water levels for about 50% of grid cells on main rivers and 25% on tributaries. Detection did not mean accuracy.

One flag combination stood out. Cells marked suspect for both water classification and geolocation often read far too high. Cells with only one of those marks had much smaller errors. The authors suggest that signals from nearby land are being placed in the river and classed as water.

They tested a filter that removes this combination and the suspect readings tied to position across the swath:

- **Before filtering:** root mean square error (RMSE) was above 60 m in every drainage-area class, driven by extreme outliers.
- **After filtering:** RMSE was 1.67 m for rivers 30 to 100 m wide and 0.34 m for rivers 100 to 300 m wide.

The cost is coverage. The filter kept 49.5% of observations below 500 m elevation and 39.4% above 1,500 m.

**Caveat.** The narrowest rivers remain a problem. For widths of 10 to 30 m, Figure 5 shows an RMSE of roughly 14 m even after filtering. Its labels also give small samples, with 17 to 67 retained pixels per width class.

![Bar charts of water level error and share of readings within 1 m before and after filtering, with maps of Japan showing retained data and station error](figures/10-fig5.png)

*Figure 5 from Liu et al. (2026). Orange bars show the error left after filtering, which is still large for the narrowest rivers. License: CC BY 4.0.*

[Paper](https://doi.org/10.3178/hrl.26-00018) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543104265721114625)

### 11. PhysicsNeMo offers open tools for physics-based AI, including flood models
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543373316842123264 -->
<!-- type: tool -->

**NVIDIA's PhysicsNeMo is an open-source PyTorch framework for building AI models of physical systems.** It provides ready-made model parts and full training recipes for weather, fluid flow, structures, the subsurface and more. Models can train on regular grids, meshes, point clouds or graphs, and across several GPUs.

Matthew Lyddall's post says it trains surrogate models 100,000 times faster than fluid dynamics simulations. We did not find that figure in the project's README, so treat it with care. For hydrologists, the useful starting point is the flood modeling folder, which includes HydroGraphNet, covered later in this issue.

[Code](https://github.com/NVIDIA/physicsnemo) · [Flood examples](https://github.com/NVIDIA/physicsnemo/tree/main/examples/weather/flood_modeling) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543373316842123264)

### 12. Raising groundwater against drought doubled simulated flooding in a Dutch catchment
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7538713964663422976 -->
<!-- doi: 10.1111/jfr3.70296 -->
<!-- type: paper -->

> **3.0 to 5.5 km²** rise in simulated flooded area in a 100-year winter storm

**Christopher Wittmann and colleagues, from Deltares and Wageningen University & Research, published a paper in the *Journal of Flood Risk Management* (2026) on how drought measures that raise groundwater change flood hazard.**

**Summary.** After recent droughts, water managers in the sandy lowlands of Europe are removing drains and raising stream beds to keep groundwater high. Wetter ground has less room for storm rain, yet flood and drought are often assessed separately.

The authors modeled a 50 km² catchment in the southern Netherlands. They tested an ambitious package: no ditches, tile drains or irrigation pumping within 200 m of groundwater-dependent nature areas and water bodies, plus higher stream levels. A groundwater model ran under a drier-summer, wetter-winter climate scenario for 2050. Its output then fed a flood model for four-day winter storms with return periods of 2, 10 and 100 years.

**Findings.** The measures did their drought job. Average groundwater rose by 0.17 m in summer, which largely offset the drying expected in the scenario. It also rose by 0.23 m in winter.

But simulated flooding got worse:

- **Flooded area** went from about 1.6 to 3.7 km² in the 2-year storm and from 3.0 to 5.5 km² in the 100-year storm.
- **Flood volume** roughly tripled.
- **Peak flow at the outlet** rose by 13% and 9% in the same two storms.

Peaks also arrived later, by 30 and 6 hours. Water sat on the land surface and drained slowly, but this storage was not enough to lower the peak downstream.

Storm size still controlled most of the streamflow. Flooded area depended more on the measures than on the storm.

**Caveat.** These are first-order estimates. The flood model could not be calibrated because there were no streamflow observations. Ponded water could not soak back into the ground, and intense summer storms were not tested.

![Two maps of simulated flooding in a 2-year and a 100-year storm, with areas flooded only under the measures in green and areas flooded in both cases in blue](figures/12-fig7.png)

*Figure 7 from Wittmann et al. (2026). Dark green marks land that floods only with the measures, mostly along the streams. License: CC BY.*

[Paper](https://doi.org/10.1111/jfr3.70296) · [Data](https://doi.org/10.4121/6AC0CBC7-58E1-4210-BD68-639E20174454.V2) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7538713964663422976)

### 13. Trees supply little of the evapotranspiration at a Rockies treeline
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543736314077241349 -->
<!-- doi: 10.1002/hyp.70845 -->
<!-- type: paper -->

> **13% and 18%** average share of evapotranspiration from trees in 2024 and 2025

**R. Xiao and colleagues, from the University of Waterloo and the University of Saskatchewan, published a paper in *Hydrological Processes* (2026) on how water loss is split between trees and other surfaces at a subalpine treeline.**

**Summary.** Headwaters in the Canadian Rockies supply water to the Prairies. Treelines there are a patchwork of tree islands and krummholz, which are stunted, wind-shaped trees. Few studies have separated tree water use from other evaporation in such cold places.

The authors worked at 2,300 m in the Kananaskis Valley, Alberta, over two growing seasons. A flux tower measured total evapotranspiration (ET). Sap flow sensors on 12 trees, nine of them in 2024, measured transpiration, which was scaled up to the stand.

**Findings.** Most of the water did not pass through the trees. ET averaged 2.26 mm a day in 2024 and 2.38 mm in 2025, while tree transpiration averaged 0.22 and 0.35 mm. Trees supplied more than 60% of ET on only one day in two seasons. The authors attribute the rest mainly to evaporation from soil and wet surfaces.

Bigger trees used more water. The largest, about 10 cm in stem diameter, averaged 0.61 liters a day in 2025, against 0.11 to 0.34 liters at the other plots.

In 2025 the snow-free period lasted 129 days, 20 more than in 2024, and May to September brought 142 mm of precipitation instead of 579 mm. Sap flow within individual trees was higher in 2025. The rise in the trees' share of ET is less certain: nearly twice as many sensors were working, and the increase was not significant once the largest trees were left out.

**Caveat.** Transpiration from shrubs, herbs and small seedlings was not measured, so the non-tree share is an upper bound. Both seasons were cooler than the 1981 to 2010 normal, so the results do not test a response to warming.

![Daily bars of evapotranspiration and tree transpiration in 2024 and 2025, with lines for their ratio and the number of working sensors](figures/13-fig8.png)

*Figure 8 from Xiao et al. (2026). Green bars, the tree share, stay small beside the blue bars of total evapotranspiration. License: CC BY.*

[Paper](https://doi.org/10.1002/hyp.70845) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543736314077241349)

### 14. Riparian groundwater does not always lead the stream during storms
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7539815147733962753 -->
<!-- doi: 10.5194/hess-30-8017-2026 -->
<!-- type: paper -->

> **76%** of events at one Mediterranean site where the stream responded first

**José L. J. Ledesma and colleagues, from Spain's National Museum of Natural Sciences and the Helmholtz Centre for Environmental Research, published a paper in *Hydrology and Earth System Sciences* (2026) on how streams and riparian groundwater respond together to rain.**

**Summary.** Runoff in forest headwaters is often assumed to pass through the riparian zone, the wet strip beside the stream. If so, groundwater there should rise before the stream does. That matters for water chemistry, because soil layers hold different solutes.

The authors compared 209 rainfall events in four forest catchments: semiarid and subhumid Mediterranean sites in Spain, a temperate site in Germany and a boreal site in Sweden. For each event they measured how far groundwater rose per unit of streamflow, and which of the two responded first. They then related these to rainfall, prior wetness and season.

**Findings.** Rainfall amount and prior wetness were the main controls on how strongly stream and groundwater each responded. How the two moved together depended on the site.

- **Temperate and boreal:** groundwater led in 56% and 59% of events. Shallow, permeable soil layers were usually active.
- **Semiarid Mediterranean:** 53% of events had no clear leader.
- **Subhumid Mediterranean:** the stream led in 76% of events.

At the Spanish sites, water usually moved through deeper, less permeable layers. Shallower paths switched on only with enough rain on wet ground. Intense rain after wet conditions went with faster stream responses, and the authors hypothesize that small temporary tributaries deliver that early water.

In warm periods at the German site, the riparian zone seemed to contribute little while the stream still reacted quickly.

**Caveat.** The timing is hard to predict. Statistical models explained only 16 to 37% of the variation in which responded first. Each site is represented by one well, and the sources of the fast stream water were inferred, not traced.

![Stacked bars showing the share of events with clockwise, anticlockwise or no hysteresis at the four sites](figures/14-figB2.png)

*Figure B2 from Ledesma et al. (2026). Clockwise (grey) means groundwater responded first; anticlockwise (pink) means the stream did. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/hess-30-8017-2026) · [Data](https://doi.org/10.4211/hs.3f23e726ed704da584e533c7e62b08cb) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7539815147733962753)

### 15. nx-backbone finds the links that matter in a tangled network
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543496547473485824 -->
<!-- type: tool -->

**Brian Keegan released nx-backbone, a Python package that thins out large networks.** A network of a few thousand nodes can have hundreds of thousands of links, too many to draw or interpret. A "backbone" keeps only the ones that matter for your question.

The package works with NetworkX and, according to the post, has 75 methods. Some keep links that are stronger than chance would give. Others keep the fewest links that preserve distances or flow. It handles weighted, directed, two-mode and changing networks. The documentation is a strong point, with a guide to choosing a method and a full worked case. The post announced version 1.0, and the docs now show 1.1.0.

[Docs](https://www.brianckeegan.com/nx-backbone/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543496547473485824)

### 16. Smart stormwater networks need governance as much as control technology
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543811446833426433 -->
<!-- doi: 10.1080/1573062x.2026.2783413 -->
<!-- type: paper -->
<!-- no-figure: full text not available here, written from the abstract -->

**Wei D. Xu and colleagues from the University of Melbourne published a paper in *Urban Water Journal* (2026) on how to design a network of stormwater storages controlled in real time.**

**Summary.** Real-time control means monitoring a system and adjusting it as weather and operating conditions change. The authors set out the main design elements of a "smart stormwater network", in which many storages are managed together to meet several goals. They illustrate these with a trial in Melbourne, Australia, a testbed for later research on feasibility and effectiveness.

**Findings.** The network would link water agencies, local government, businesses and individuals, with storages on both public and private land. The authors say this mix raises its own governance and operating questions. They argue that design needs hydrological, ecological, social and economic input. Without it, a network could have perverse effects or fail to be adopted. The abstract gives no performance figures from the trial.

Based on the abstract.

[Paper](https://doi.org/10.1080/1573062x.2026.2783413) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543811446833426433)

### 17. Rustata runs Stata scripts for free, but it is still in beta
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544119221996220416 -->
<!-- type: tool -->

> **16.2×** median speed-up claimed by the developer over 1,392 papers

**Martin Halla pointed to Rustata, a free and open-source program that runs Stata scripts without Stata.** Stata is paid statistics software that is common in economics. Halla, who has used it for more than 25 years, says Aniket Panjwani built Rustata with AI.

It comes in browser, desktop and command-line versions and is not affiliated with StataCorp. The speed figure is the developer's own benchmark. The project is still in beta, and its README says to compare results with Stata's before relying on them. It looks useful for rerunning old scripts or teaching, as long as you check the output.

[Site](https://rustata.org) · [Code](https://github.com/AIEconomist/rustata) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544119221996220416)

### 18. Australian coastal waters grew darker while surface chlorophyll fell
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544053349365592065 -->
<!-- doi: 10.1038/s43247-026-04356-4 -->
<!-- type: paper -->

> **4.46%** median fall in surface chlorophyll-a around Australia, 2003 to 2022

**S. L. Kesav Unnithan and colleagues, from Australia's national science agency CSIRO and partner institutes, published a paper in *Communications Earth & Environment* (2026) on two decades of change in Australian coastal water quality.**

**Summary.** Satellites have tracked ocean color for decades, but standard methods struggle near the coast. Sediment, dissolved organic matter and algae all change the color of the water at once.

The authors started from 264 field samples that paired water chemistry with optical measurements. They expanded these into 4 million simulated cases and trained a neural network on them. The network reads daily images from the MODIS-Aqua satellite and estimates suspended sediment, dissolved organic carbon and chlorophyll-a together. Light attenuation, a measure of how quickly light fades with depth, is then calculated from the results. Trends cover 2003 to 2022, with the seasonal cycle removed. Regional medians use only pixels with a statistically significant trend.

**Findings.** Chlorophyll fell and light attenuation rose together in 11 of the 13 coastal and offshore zones. More algae therefore cannot explain the darker water.

- **Chlorophyll-a:** the decline was stronger within 50 km of land than offshore. Zone medians reached −15.22% on the northern coast and −13.16% on the southeastern coast. The offshore Coral Sea and offshore southwest rose slightly.
- **Light attenuation:** it rose in every zone, by 3.35% to 13.74%. The largest increases were in the offshore Coral Sea and offshore Great Barrier Reef.
- **Dissolved organic carbon:** it changed little in most zones.
- **Daytime sea surface temperature:** it rose by about 0.58 °C overall.

Month to month, light attenuation followed suspended sediment more closely than it followed chlorophyll or dissolved carbon. The authors see particles as a main contributor and suggest that less light, added to warming, may help explain the chlorophyll decline.

**Caveat.** Sediment does not explain every zone. Its median fell by 14.40% in the offshore north, where attenuation still rose by 9.33%. The study also relies on one sensor and did not measure nutrients, mixing or chlorophyll below the surface, so the causes remain inferred.

Open Figure 3 in the paper to see maps and zone-by-zone changes for all five variables.

[Paper](https://doi.org/10.1038/s43247-026-04356-4) · [Data](https://doi.org/10.25919/x57d-a792) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544053349365592065)

### 19. Scientists use Claude mostly for data analysis and writing
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544161385853771776 -->
<!-- doi: 10.3386/w36184 -->
<!-- type: paper -->

> **33.7%** of research sessions on Claude were data analysis, the largest category

**Johannes Hermle of Anthropic and colleagues released a working paper through the National Bureau of Economic Research (2026) on how researchers use Claude, Anthropic's AI model.**

**Summary.** Several studies infer how much scientists use AI from their published papers. The authors looked at usage records instead, which show the task involved. An automated classifier labeled 207,049 research sessions from August and September 2026 by field and task. Of these, 128,914 came from Claude's general interfaces and 78,135 from Claude Code, its coding tool.

They compared each task's share of sessions with its estimated share of researchers' time. They also surveyed 528 scientists and built a model of how much AI could speed up research.

**Findings.** Use was uneven across tasks.

- **Data analysis:** 33.7% of Claude sessions and 48.1% of Claude Code sessions, against 27.6% of research time.
- **Writing and communication:** 32.0% of Claude sessions, against 16.0% of time.
- **Data gathering:** 11.5% of Claude sessions, against 28.6% of time.
- **Generating ideas:** 4.2% of Claude sessions, against 7.1% of time. Surveyed scientists rated this the most important step for a major result.

Computer science, mathematics and statistics used Claude heavily for their number of researchers. Medicine and lab-based sciences such as chemistry used it less. The fifth of tasks that a language model rated as best suited to AI drew two to four times the use that research time would predict.

The model estimates that today's AI, if widely adopted, could free 27% to 52% of research time across fields. That would multiply output by 1.35 in the arts and by 2.02 in statistics. These are calculations, not observed gains. They assume AI work matches human quality and leave out equipment costs. Physical work limits the gain in lab and field sciences.

**Caveat.** Seven of the nine authors are employed by Anthropic and receive pay, including equity, from it. The company supported the study and supplied the usage data. The paper is not peer reviewed and covers only Claude. Survey respondents came from Anthropic's science grant programs, so they are likelier than average to use AI, and their answers feed the model. The classifier matched the correct task in 69% of synthetic test sessions.

Open Figure 3 in the paper to compare session shares with research time for each task.

[Paper](https://doi.org/10.3386/w36184) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544161385853771776)

### 20. One flow-driven pattern explains almost half of a river's water quality
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544870838941143042 -->
<!-- doi: 10.5194/hess-30-7399-2026 -->
<!-- type: paper -->

> **46%** of water quality variance captured by one pattern tied to flow and season

**Kenneth Gutiérrez-García and colleagues, from the Leibniz Centre for Agricultural Landscape Research, the University of Potsdam and the Helmholtz Centre for Environmental Research, published a paper in *Hydrology and Earth System Sciences* (2026) on untangling the processes behind river water quality.**

**Summary.** Sensors now record river chemistry every few minutes, but catchment-wide and in-channel processes overlap in the signal.

The authors used principal component analysis (PCA), which splits many related time series into a few independent patterns. They applied it to five stations on the Bode River and its tributary the Selke in Germany. Each station recorded discharge, temperature, turbidity, nitrate, pH and electrical conductivity every 15 minutes. The abstract describes seven years of data, while the methods give November 2013 to December 2019.

**Findings.** Eight patterns together explained 84% of the variance. The first three have the clearest interpretations:

- **Flow and season (46%).** Nitrate tended to rise with discharge at all five stations, in forested and farmed areas alike. The authors read this as nitrate flushed from soils at high flow.
- **Salty groundwater (13.2%).** This pattern was strongest at low flow. It affected conductivity most at the two downstream stations, which the authors link to a salt dome below.
- **Photosynthesis (6.4%).** pH rose by day and fell at night, mainly at the two downstream stations and one station in the transition zone.

The other five patterns were smaller and more local. Three followed turbidity, often peaking with discharge. One matched pH changes at the most upstream station, just below a plant that treats acid mine drainage. The last followed nitrate at the two downstream stations, with a seasonal cycle and brief dilution during some events.

**Caveat.** PCA finds patterns, not causes. Patterns five to eight each explain less than 5% of the variance, and the authors treat their meaning as tentative.

![Stacked bars for six water quality variables at five stations, showing how much variance each of eight patterns explains](figures/21-fig4.png)

*Figure 4 from Gutiérrez-García et al. (2026). Grey, the flow pattern, dominates nitrate and discharge, while pH and turbidity have mixed local drivers. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/hess-30-7399-2026) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544870838941143042)

## Keep up this week

### 21. Research courses for PhD students, and which are still free
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7305219697745035265 -->
<!-- type: news -->

**Emmanuel Tsekleves shared a list of courses on research methods and scientific writing.** The post is from 2025 and calls them all free. That needs a second look now.

Five of them are still on Coursera, including Writing in the Sciences (Stanford), How to Write and Publish a Scientific Paper (École Polytechnique) and Introduction to Systematic Review and Meta-Analysis (Johns Hopkins). In August 2025, Coursera replaced free auditing with a free preview of the first module in nearly every course. A certificate costs money, though financial aid is available.

Yale's six-module Fundamentals of Qualitative Research Methods opens on Yale's own site without a login.

[Writing in the Sciences](https://www.coursera.org/learn/sciwrite) · [Writing a paper](https://www.coursera.org/learn/how-to-write-a-scientific-paper) · [Systematic review](https://www.coursera.org/learn/systematic-review) · [Yale course](https://medicine.yale.edu/media-player/1201) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7305219697745035265)

### 22. Carbon flux data improve evaporation estimates more than transpiration estimates
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7308499365839454209 -->
<!-- doi: 10.1002/hyp.70083 -->
<!-- type: paper -->

> **0.68 to 0.78** rise in evaporation KGE after adding carbon flux variables

**Kanak Kanti Kar and colleagues, from the University of Nebraska-Lincoln and partner institutions, published a paper in *Hydrological Processes* (2025) on splitting evapotranspiration into its two parts at a dryland site.**

**Summary.** Evapotranspiration (ET) combines evaporation from surfaces with transpiration through plants. Flux towers measure the total, but separating the parts is difficult. The authors tested whether machine learning could estimate each part and show what drives it.

They used daily data from a sagebrush site at Reynolds Creek, Idaho. ET came from a flux tower. Transpiration came from sap flow sensors on shrubs, scaled up by leaf area, for 889 days between May 2015 and October 2017. Evaporation was the difference between the two. Random forest models were trained on the first 80% of the record, with the last 20% kept for testing. Inputs were weather and soil variables, carbon flux variables (plant uptake, ecosystem respiration and their net exchange), or both. A method called SHAP then ranked how much each input shaped the predictions.

**Findings.** Using both groups of inputs gave the best KGE for all three targets, but the gain varied.

- **Evaporation:** 0.679 with weather and soil, 0.568 with carbon fluxes and 0.783 with both.
- **Transpiration:** 0.614, 0.277 and 0.626.
- **Total ET:** 0.855, 0.781 and 0.865.

Weather and soil variables therefore did most of the work, and carbon fluxes alone were poor for transpiration.

The leading inputs differed too. In the combined model, shallow soil water dominated evaporation, with a mean SHAP value of 0.35, and total ET, at 0.29. For transpiration, shallow soil water (0.12) and the dryness of the air (0.11) were almost equal. With weather and soil inputs only, air dryness led transpiration at 0.20. Net carbon exchange ranked second for evaporation in the combined model, at 0.10.

**Caveat.** This is one site with one model type, and SHAP shows what the model relied on, not what causes the flux. The text also gives ecosystem respiration a SHAP value of 0.28 for ET, while Figure 5 shows about 0.05.

![Bar chart of mean SHAP values for ten inputs, with separate bars for evapotranspiration, transpiration and evaporation](figures/23-fig5.png)

*Figure 5 from Kar et al. (2025). Shallow soil water has the longest bars for evaporation (E) and total ET, while air dryness matters mainly for transpiration (T). License: CC BY-NC.*

[Paper](https://doi.org/10.1002/hyp.70083) · [Data](https://ameriflux.lbl.gov/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7308499365839454209)

### 23. A 2025 guide to using ChatGPT in academic work
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7310620534327635969 -->
<!-- type: news -->

**Asad Naveed shared some basic ways of using ChatGPT for routine academic tasks, and announced a seven-week course on publishing a paper with AI.** The post stresses that most journals now ask authors to declare AI use that goes beyond improving the language.

This is an older post. The course was due to start on March 29, 2025, and its page still shows only a waitlist. Treat it as a pointer to the topic, and check your target journal's current AI policy before you submit.

[Course page](https://asad-naveed.kit.com/1971678239) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7310620534327635969)

### 24. pytRIBS makes a detailed watershed model easier to set up in Python
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7311048612006768640 -->
<!-- doi: 10.1016/j.envsoft.2025.106432 -->
<!-- type: paper -->

> **5** preprocessing classes prepare the project, mesh, soil, land cover and weather inputs

**L. Wren Raming from Arizona State University and colleagues published a paper in *Environmental Modelling & Software* (2025) on pytRIBS, a Python package for running the tRIBS watershed model.**

**Summary.** tRIBS simulates water above and below ground on a mesh of triangles that can be fine where terrain is complex and coarse where it is not. It has been used from single hillslopes up to a river basin of about 21,000 km². Setting up a run has meant many separate steps, often in proprietary mapping software. Those steps are slow and hard for anyone else to repeat.

pytRIBS moves the whole workflow into Python scripts or notebooks.

**What it does.**

- **Before the run:** it delineates the watershed from an elevation map, then downloads global soil data and North American weather data and converts both to tRIBS format. Land cover is the exception, because you supply your own data.
- **Mesh:** it uses wavelets, a mathematical tool that separates coarse from fine terrain detail. One threshold controls how much detail the mesh keeps.
- **Running:** the model can run in a Docker container, which avoids compiling its C++ code on each computer. It can also split the mesh for parallel runs.
- **After the run:** it merges the outputs, plots them and supports analysis of single mesh elements or the whole basin.

The authors demonstrate it on Newman Canyon, a watershed of about 60 km² near Flagstaff, Arizona, covered mostly in ponderosa pine. A public notebook walks through each step, so it is a good place to start.

**Caveat.** The example shows setup, not skill. It has no spin-up or calibration, and the paper does not compare results with observations. Weather data are downloaded at a single point, and the authors say the soil, land and weather tools need refining.

The paper describes version 0.5.0. The code's README now lists version 1.0.0, the first stable release, which works with tRIBS 6.0.0 and does not accept input files made for older versions.

Open Figure 4 in the paper to see how the mesh for Newman Canyon changes with the threshold.

[Paper](https://doi.org/10.1016/j.envsoft.2025.106432) · [Code](https://github.com/tRIBS-Model/pytRIBS) · [Example notebook](https://zenodo.org/records/13988020) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7311048612006768640)

### 25. Soils lost over 2,600 gigatonnes of water and have not recovered
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7311296240309198848 -->
<!-- doi: 10.1126/science.adq6529 -->
<!-- type: paper -->

> **1,614 gigatonnes** of soil moisture lost between 2000 and 2002

**Ki-Weon Seo from Seoul National University and colleagues published a paper in *Science* (2025) on a lasting drop in the water stored in the world's soils.**

The authors used soil moisture from the ERA5 reanalysis, which blends weather observations with a model. It shows a sharp drop of about 1,614 gigatonnes from 2000 to 2002. For scale, Greenland lost about 900 gigatonnes of ice from 2002 to 2006. Soils then lost another 1,009 gigatonnes from 2003 to 2016.

Two independent measurements support this. Global mean sea level rose about 4.4 mm, and Earth's pole shifted about 45 cm, both consistent with water leaving the land.

The likely cause is too little rain while evapotranspiration stayed stable. Soil moisture had not recovered as of 2021, and the authors consider recovery unlikely under present climate conditions. A short commentary by Luis Samaniego of the Helmholtz Centre for Environmental Research appeared in the same issue. Based on the abstract.

[Paper](https://doi.org/10.1126/science.adq6529) · [Commentary](https://doi.org/10.1126/science.adw5851) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7311296240309198848)

### 26. Physics-guided flood network cuts depth error and runs in 0.2 seconds
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7317935011440058369 -->
<!-- doi: 10.1111/mice.13484 -->
<!-- type: paper -->

> **67%** lower water depth error than a basic graph network, averaged over simulated test floods

**Mehdi Taghizadeh and colleagues, from the University of Virginia and NVIDIA, published a paper in *Computer-Aided Civil and Infrastructure Engineering* (2025) on a neural network that forecasts flood depth.**

**Summary.** Detailed hydraulic models are accurate but slow. Neural networks can copy them quickly, yet they may create or lose water, and their errors grow as each forecast step feeds the next. The authors built HydroGraphNet to reduce both problems. It is a graph neural network (GNN), which works on irregular meshes.

Training penalizes forecasts that break the water balance. A component called a Kolmogorov–Arnold network (KAN) lets users see how the model responds to each terrain input. The team ran 525 simulations in HEC-RAS, a standard hydraulic model, for the White River near Muncie, Indiana. River flows and rainfall were randomly scaled from historical records, and the flow records came from the Iowa River. The mesh had 4,787 points at 80 m resolution. Only 5% of the runs were kept for testing.

**Findings.** Averaged over test runs and time steps, HydroGraphNet came closest to HEC-RAS.

- **Depth error (RMSE):** 0.18 m, against 0.55 m for a GNN without the physics penalty or KAN, and 0.27 m for a grid-based network called UNet.
- **NSE:** 0.89, 0.44 and 0.83 in the same order.
- **Overlap of areas deeper than 0.3 m (critical success index, where 1 is perfect):** 0.87, 0.55 and 0.76.

The gap widened with time. At the last step, close to 15 hours, error was 0.28 m for HydroGraphNet and 1.16 m for the basic GNN, which also flooded too much land. KAN helped accuracy as well: without it, average error rose to 0.27 m.

A 15-hour forecast took 0.2 seconds, against about 130 seconds for HEC-RAS. That is roughly 650 times faster, although the paper says over three orders of magnitude.

**Caveat.** The scores measure agreement with simulations, not observed floods. The model was tested on one river reach, and the authors say it may not transfer to other places without more training.

![Three line charts over 15 hours comparing HydroGraphNet with a baseline network on depth error, flood overlap and mass balance error](figures/27-fig6.png)

*Figure 6 from Taghizadeh et al. (2025). The baseline's depth error (a) keeps growing, while HydroGraphNet's levels off. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1111/mice.13484) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/weather/flood_modeling/hydrographnet) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7317935011440058369)

### 27. Correcting rainfall forecasts first improves National Water Model flow forecasts
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7320845134495891457 -->
<!-- doi: 10.1175/jhm-d-24-0111.1 -->
<!-- type: paper -->

> **Day 7** is how far ahead streamflow forecasts were generally skillful

**Erin Towler from the National Oceanic and Atmospheric Administration's (NOAA) Physical Sciences Laboratory and colleagues published a paper in the *Journal of Hydrometeorology* (2025) on correcting rainfall forecasts before they enter a river model.**

The National Water Model (NWM) has so far used weather forecasts issued at different times as its ensemble. The authors instead ran it with a true medium-range ensemble, about seven days ahead, for several rain-fed catchments in Northern California during a very wet year.

They corrected the rainfall in two steps. The first adjusted its amounts and spread. The second put the values back in an order that keeps realistic patterns in space and time.

Correction made the streamflow forecasts more accurate, gave them a better spread and reduced underestimation. Rainfall was generally skillful out to day 4 and streamflow to day 7, including rain above 75 mm. Results were less consistent for the most extreme flows. The authors suggest using NWM ensembles in priority basins where the weather is fairly predictable. Based on the abstract.

[Paper](https://doi.org/10.1175/jhm-d-24-0111.1) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7320845134495891457)

### 28. Dust sped up Colorado River snowmelt every spring for 23 years
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7320471614796484609 -->
<!-- doi: 10.1029/2024gl112757 -->
<!-- type: paper -->

> **6 mm** of extra melt per clear spring day from dust, at the basin's median

**Patrick Naple and colleagues from the University of Utah and partner institutions published a paper in *Geophysical Research Letters* (2025) on how dust darkens snow and speeds melt in the Upper Colorado River Basin.**

**Summary.** Snowmelt supplies about 85% of streamflow in the Colorado River Basin. Dust from nearby drylands darkens the snow, which then absorbs more sunlight. Ground study plots may not represent the wider headwaters.

The authors used daily, gap-filled images from the MODIS satellite sensor for 2001 to 2023. They estimated dust radiative forcing, the extra solar energy the snow absorbs because of dust, and converted it to melt. They kept only pixels with at least 95% snow cover and focused on April and May.

**Findings.** Dust added to melt in every spring of the record. The basin-wide spring median forcing was 77 W/m². That equals 0.8 mm of water per hour at the time of the satellite pass, or about 6 mm over a clear day.

- **By year:** median forcing ranged from 62 W/m² in 2017 to 91 W/m² in 2009. Daily melt from dust was 7.4 mm in dusty 2009 and 5.2 mm in 2019, a low-dust year.
- **By month:** forcing rose from 67 W/m² in April to 96 W/m² in May.
- **By place:** impacts were strongest between 2,800 and 3,600 m and south of 41°N, in the Colorado Rockies.

Forcing fell slightly over the record, by 0.42 W/m² per year in spring. The trend is significant but small next to the uncertainty. It did not line up with drought periods, and its cause remains unclear.

**Caveat.** Against 19 years of ground data at one site, the root mean square error was 50 W/m². The authors trust the patterns more than the absolute values. The study estimates melt, not changes in river flow.

![Heat map of daily dust forcing in April and May by year, beside violin plots of spring forcing for 2001 to 2023 with a slightly falling trend line](figures/29-fig2.png)

*Figure 2 from Naple et al. (2025). Forcing builds toward late May in most years (A), while the yearly median drifts down slightly (B). License: CC BY.*

[Paper](https://doi.org/10.1029/2024gl112757) · [Code](https://github.com/UofU-Cryosphere/MODDRFS_processing) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7320471614796484609)

### 29. Training on uncertain high-water marks improves flood depth estimates
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7314996938846666752 -->
<!-- doi: 10.1029/2024wr039244 -->
<!-- type: paper -->

> **1.13 to 0.13 m** drop in off-channel depth error with high-water marks and their uncertainty

**Maryam Pakdehi and Ebrahim Ahmadisharaf from the FAMU-FSU College of Engineering published a paper in *Water Resources Research* (2025) on estimating past flood depths in coastal watersheds with machine learning.**

**Summary.** Flood models are usually checked against stream gauges, because few measurements exist away from the channel. A physics-based model may carry over to the floodplain, but it is unclear whether a machine learning model can. High-water marks, the traces a flood leaves, could help, but they are uncertain.

The authors trained a small neural network to estimate maximum water depth in the Lower Hudson watershed during Hurricane Ida in 2021. They had 116 stream gauges and 250 high-water marks. Three versions used gauges only, gauges plus marks, or both with a new loss function. That function gives no penalty when a prediction falls inside a mark's uncertainty range, which runs from ±0.02 m for excellent marks to ±0.12 m for poor ones.

**Findings.** The gauge-only model worked at gauges but not on land. It learned from deep channel water and overestimated elsewhere. Mean absolute error fell as information was added:

- **Gauges only:** 0.48 m at gauges and 1.13 m at high-water marks.
- **Gauges plus marks:** 0.52 m and 0.29 m.
- **With mark uncertainty:** 0.20 m and 0.13 m.

Overall bias moved from +0.74 m to −0.13 m and then −0.03 m.

They applied the trained models, without retraining, to Hurricane Ian in South Florida and Hurricane Michael in the St. Andrew watershed in Florida. The gauge-only errors were 0.98 m and 1.23 m. The uncertainty version cut them to 0.61 m and 0.60 m, with bias near zero. For Ian, adding uncertainty reduced the bias but not the error, which was already 0.61 m with marks alone.

**Caveat.** Errors away from the training watershed were about four times the 0.15 m overall error at home. The authors advise caution with unseen storms and places. Training used one storm in one watershed, and the penalty setting in the loss function was tuned for that site.

![Bar charts of mean absolute error and bias at stream gauges, high-water marks and overall for three training scenarios](figures/30-fig4.png)

*Figure 4 from Pakdehi and Ahmadisharaf (2025). Error at high-water marks (HWMs, blue) shrinks from S1, gauges only, to S3, with uncertainty included. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1029/2024wr039244) · [Code](https://doi.org/10.5281/zenodo.15127016) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7314996938846666752)

### 30. Satellite rainfall matches dense gauges for Po River flow simulation
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7320829725214425089 -->
<!-- doi: 10.3389/fsci.2023.1190191 -->
<!-- type: paper -->

> **0.82** median KGE for river flow with merged satellite rainfall, against 0.79 with gauges

**Luca Brocca and colleagues from Italy's National Research Council and partner institutions published a paper in *Frontiers in Science* (2024) on building a digital twin of the land water cycle.**

**Summary.** A digital twin is a detailed computer replica used to monitor a system and test scenarios. For water, it needs data at about 1 km and hourly steps, finer than most satellite products offer. The paper describes a prototype funded by the European Space Agency, DTE Hydrology, and sets out what a full version would need.

The prototype combines satellite and modeled soil moisture, rainfall, evaporation and river discharge. It began in Italy's Po River Basin and now covers the Mediterranean Basin. To test its rainfall, the authors ran a hydrological model with six rainfall inputs, recalibrating it for each. They compared simulated with observed flow at 18 stations for 2016 to 2019.

**Findings.** The project's rainfall product merges three satellite sources, two of them derived from soil moisture. It performed about as well as ground data, in a basin with 640 rain gauges. Median KGE for river flow was:

- **Ground data:** 0.79 with gauges and 0.81 with gauges plus radar.
- **Merged project product:** 0.82.
- **Single satellite products:** 0.77 for rainfall inferred from soil moisture (ASCAT satellite sensor), and 0.66 for NASA's IMERG rainfall product (0.67 in the figure).

Satellite estimates of discharge itself, tested at five stations along the Po, averaged an NSE of 0.81 and a KGE of 0.88. Their coefficients had been calibrated to gauge records.

The platform includes what-if tools for floods and water supply. The flood tool gives discharge at six Po stations for preset soil moisture and 30-day rainfall. The one-day-ahead forecast at Pontelagoscuro shown in the LinkedIn post is not in the paper.

**Caveat.** The 18 stations include 11 used for calibration and only seven for validation. The products were validated over 70,000 km² and four years, so the authors call for tests in other regions and climates.

![Box plots of KGE at 18 stations for six rainfall inputs, with medians from 0.67 for IMERG to 0.82 for the DTE Hydrology product](figures/31-fig4.png)

*Figure 4 from Brocca et al. (2024). The merged product (far right) has a median close to the two ground-based inputs (left). License: CC BY.*

[Paper](https://doi.org/10.3389/fsci.2023.1190191) · [Data](https://viewer.earthsystemdatalab.net/?dataset=hydrology) · [Project](https://www.dtehydrology.org/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7320829725214425089)
