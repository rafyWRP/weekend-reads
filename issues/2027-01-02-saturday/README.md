# Weekend Reads - Hydrology, AI, and Science: Saturday, January 2, 2027

47 min read

## New This Week

### 1. Dew is linked to greener plants only where summers are dry
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541581247941206016 -->
<!-- doi: 10.64898/2026.07.21.739924 -->
<!-- type: paper -->

> **4 of 4** western ecoregions where dew preceded greener vegetation, against 0 of 5 eastern ones

**Ioannis Lolos and colleagues, from Arizona State University and the University of California, Merced, posted a preprint on bioRxiv (2026) on how summer fog and dew relate to plant growth across the contiguous United States.**

**Summary.** Fog and dew wet leaves without rain. That can relieve water stress, but it can also spread disease and leach nutrients. Most evidence comes from local studies, so the net effect across climates was unclear.

The authors used hourly records from 1,080 weather stations for the summers of 2012 to 2023. They paired these with a satellite greenness index for the area around each station. Fog was recorded at the stations, while dew was estimated with a radiative cooling formula. Statistical models then predicted greenness after each 16-day period from fog and dew frequency. The models also included rainfall, vapor pressure deficit (VPD, the drying power of the air) and earlier greenness.

**Findings.** Dew had little or slightly negative association with greenness in the humid East. The association became more positive as summers got drier. At the most arid sites, where summer rain is nearly absent, it exceeded that of rainfall. Overall, rainfall and VPD were stronger predictors.

The pattern held when 856 stations were grouped by land cover and by side of the 100th meridian. Dew was positive in all four western groups and indistinguishable from zero in all five eastern ones.

Fog was negative in eastern grasslands, croplands and woody savannas, and clearly positive only in western urban areas, some of them near the coast.

Clear skies favor both dew and photosynthesis, which may hide harm from dew. When the authors added cloud cover to the land-cover models, dew turned slightly negative in the humid groups, and clearly so in eastern croplands.

**Caveat.** These are associations, and dew was estimated. Western shrublands and croplands had only 11 and 16 stations. This entry uses the PDF posted on July 22, 2026; the post and the current abstract give 1,079 stations.

![Dot plots of standardized effects of earlier greenness, rainfall, vapor pressure deficit, dew and fog on vegetation greenness in nine US ecoregions](figures/01-fig3.png)

*Figure 3 from Lolos et al. (2026). In the dew panel, only the four western groups sit clearly above zero. License: CC BY 4.0.*

[Paper](https://doi.org/10.64898/2026.07.21.739924) · [Code and data](https://doi.org/10.17605/OSF.IO/K5JFQ) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541581247941206016)

### 2. Rising seas could push groundwater into Rhode Island's septic zone
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7538565869916839937 -->
<!-- doi: 10.1007/s10040-026-03239-4 -->
<!-- type: paper -->

> **3.8 km²** more land with groundwater within 1.5 m of the surface by 2075, worst case

**Mamoon Ismail and colleagues, from the University of Rhode Island and Kansas State University, published a paper in *Hydrogeology Journal* (2026) on how sea-level rise and wetter conditions could change a shallow coastal aquifer.**

**Summary.** Sea-level rise also lifts the coastal water table. In southern Rhode Island, homes rely on onsite septic systems, and state rules there generally prohibit them where the seasonal high water table is less than 1.5 m below ground.

The authors built a three-dimensional groundwater flow model of a 54 km² watershed with three salt ponds and a barrier island. They calibrated it to average water levels for 2000 to 2009. Nine scenarios to 2075 then combined three rates of sea-level rise with three precipitation trends. The highest sea-level case reaches 1.0 m by 2075.

**Findings.** High sea-level rise alone lifts the simulated water table by about 1.0 m along the barrier island and pond shores, but by only 0.1 to 0.5 m farther inland. The extreme precipitation trend alone adds 0.1 to 0.4 m near the coast and up to 1.1 m in the northwest.

The area with groundwater within 1.5 m of the surface grows in every case shown, relative to 2023:

- **Current trends:** 0.25 km², or 0.5% of the watershed
- **Extreme precipitation only:** 1.4 km², or 2.6%
- **High sea-level rise only:** 2.7 km², or 5%
- **Both together:** 3.8 km², or 7%

With high sea-level rise, this includes the entire barrier island.

Flow paths shift too. A higher sea flattens the gradient toward the coast, so direct discharge to the ponds and ocean falls by 22% to 23% in the two high sea-level cases. Discharge to streams, ponds and wetlands inland rises by 49% in the combined case.

**Caveat.** Water-level data were sparse, and the calibration error was 1.9 m, larger than the 1.5 m threshold itself. The model also fixes the shoreline and leaves out pumping, storm surge and saltwater density.

![Four maps of the watershed showing land with shallow groundwater in 2023 in blue and land that becomes shallow by 2075 in red](figures/02-fig7.png)

*Figure 7 from Ismail et al. (2026). Red areas spread along the barrier island and pond shores with high sea-level rise (c), and further with extreme precipitation added (d). License: CC BY 4.0.*

[Paper](https://doi.org/10.1007/s10040-026-03239-4) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7538565869916839937)

### 3. A model coupling mistake: recharge with nowhere to go
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7541871779674406913 -->
<!-- type: tool -->

**Hakan Çelik wrote a two-minute LinkedIn article on a common mistake when joining SWAT+ and MODFLOW.** SWAT+ simulates the land surface, and MODFLOW simulates groundwater. Each can work well alone and still fail together. The costly error, Çelik says, is designing the two spatial layouts separately and finding out later that "the water has nowhere appropriate to go."

Here is why it matters. In SWAT+MODFLOW, the links between land units and groundwater cells are drawn up in a mapping program before the run, and each cell's recharge comes from the land units that overlap it. Checking that overlap early is cheaper than chasing a broken water balance later. We could read only the preview of the article.

[SWAT+MODFLOW paper](https://gmd.copernicus.org/articles/18/5681/2025/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7541871779674406913)

### 4. Streamflow signatures respond most to climate variability near their own timescale
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7536817822157615104 -->
<!-- doi: 10.1002/hyp.70811 -->
<!-- type: paper -->

> **18** synthetic climates used to separate the effects of storms, seasons and aridity

**Antônio Alves Meira Neto of Colorado State University and colleagues published a paper in *Hydrological Processes* (2026) on how climate variability at one timescale shows up in streamflow at others.**

**Summary.** Hydrologists describe streamflow with signatures, such as flood frequency curves or seasonal regimes. Most studies look at one timescale at a time. The authors asked how they connect.

They first reviewed about 30 years of studies that compare many catchments. They then ran a simple rainfall-runoff model with synthetic weather. Three storm patterns, two seasonal alignments and three aridity levels gave 18 scenarios. Annual rainfall averaged 535 mm in all of them, and the catchment properties stayed fixed, so differences came from climate alone.

**Findings.** In the reviewed studies, influence runs mostly from long to short timescales, with mean aridity shaping floods, recessions and seasonal flow. Aridity varies so widely, though, that it can hide subtler links.

In the model:

- **Floods** responded most to storm properties. Intense storms, and rain packed into fewer months, gave the largest peaks.
- **Flow duration curves** reflected storms at the high end, and seasonality and aridity at low flows.
- **Seasonal regimes** depended mainly on seasonality and aridity.
- **Annual runoff and the long-term water balance** followed aridity, with smaller imprints from seasons and storms.

When rain peaked in the season of low evaporative demand, soils stayed wetter, and both baseflow and total runoff were higher.

The authors explain the links through repeated storm and recession cycles. Each storm splits water between fast runoff and infiltration. The dry spell after it divides the stored water between evapotranspiration and baseflow. The moisture left over sets the starting point for the next storm, which carries storm effects into longer timescales.

Changing root-zone storage or the speed of slow drainage altered the size of the signatures. The ranking of climate effects largely held.

**Caveat.** This is a conceptual experiment, not a prediction for real catchments. The model has no snow, preferential flow or spatial variation.

![Matrix of circles showing how strongly storminess, seasonality and aridity influence five streamflow signatures](figures/04-fig11.png)

*Figure 11 from Meira Neto et al. (2026). The largest circle moves from storminess for floods (FFC) to seasonality for regime curves (RC) and aridity for annual and long-term balances. Sizes are qualitative ranks. License: CC BY.*

[Paper](https://doi.org/10.1002/hyp.70811) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7536817822157615104)

### 5. A free poster on soil moisture science for labs and classrooms
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542709914175971328 -->
<!-- type: news -->

**Michael Cosh shared a poster that highlights the role of soil moisture science.** It was commissioned a few years ago, and Cosh invites people to print it for their labs and classrooms.

The link opens a public Google Drive file named "3-cycles poster FINAL.zip". We did not download it, so we cannot describe the artwork. Look inside the folder before you send it to a printer.

[Poster file](https://drive.google.com/file/d/1zifficcGtqLz9VBiLHQ6kjsZkKGavJcl/view) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542709914175971328)

### 6. Colorado River headwaters streamflow carries little trace of evaporation
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7542685319540781057 -->
<!-- doi: 10.1002/hyp.70829 -->
<!-- type: paper -->

> **1.8%** median evaporation signal in annual streamflow at sites with little reservoir influence

**Carleton Bern and colleagues from the U.S. Geological Survey published a paper in *Hydrological Processes* (2026) on what water isotopes reveal about evaporation in the headwaters of the Colorado River.**

**Summary.** Evaporation leaves heavier isotopes of oxygen and hydrogen behind in the remaining water. Comparing streamflow with rain and snow can therefore show how much evaporation the stream water went through. Water that evaporates completely or is taken up by plants leaves little trace, so the method captures only part of the loss.

The authors analyzed 473 streamflow samples from 20 sites, collected from June 2020 to June 2023. The watersheds range from 27 to 46,300 km². Archived precipitation samples from six stations defined the starting composition at different elevations.

**Findings.** Individual samples showed evaporation of up to 11% of the water, with a median of 4.8%. Values were lower during snowmelt, when most of the water flows. Weighted over the year, the median fell to 1.8% at sites with little reservoir influence. It was 5.0% at the nine sites with large reservoirs upstream.

In 17 of the 20 watersheds, this evaporation made up less than 3% of estimated annual evapotranspiration. Estimates from other studies, global or outside the tropics, put evaporation at 10% to 41% of evapotranspiration.

Conditions moved from severe or extreme drought in 2021 to slightly wet in 2023, yet individual samples showed no strong shift and annual values declined only modestly. Drier watersheds did have a stronger signal, most clearly where reservoirs had little influence.

The authors suggest that snowmelt enters the ground quickly through preferential flow paths such as fractures and root channels. Rocky terrain, coarse soils, frozen ground and snow cover would all help shield it from evaporation. Snow also accumulates where and when evaporative demand is low.

**Caveat.** Preferential flow is inferred, not measured. The choice of precipitation reference was the largest source of uncertainty, and the evapotranspiration estimate is simply precipitation minus streamflow.

![Three plots of annual evaporation signal by water year, drainage area and aridity index for sites with less and more reservoir influence](figures/06-fig9.png)

*Figure 9 from Bern et al. (2026). Sites with more reservoir influence (red) mostly sit above those with less (blue), and the signal rises with aridity (c). The white diamond is a site affected by hot springs. License: CC BY.*

[Paper](https://doi.org/10.1002/hyp.70829) · [Data](https://doi.org/10.5066/P13O4ROK) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7542685319540781057)

### 7. Maghreb climate and deep soils dried without a matching streamflow trend
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7532802598618451968 -->
<!-- doi: 10.1002/joc.70693 -->
<!-- type: paper -->

> **0 of 48** river stations with a significant trend in annual streamflow drought, 1970 to 2015

**Besma Boudiaf, of the University of Badji Mokhtar Annaba and the University of Montpellier, and colleagues published a paper in the *International Journal of Climatology* (2026) on how drought moves from climate to soil to rivers in North Africa.**

**Summary.** A dry climate does not always mean an equally dry river, because soils, aquifers and water use sit in between. The authors followed drought through these stages in Morocco, Algeria and Tunisia.

They used monthly streamflow from 48 stations for 1970 to 2015. Three drought indices covered periods of 1 to 12 months. One tracks precipitation minus evaporative demand, one soil moisture at three depths, and one streamflow. The climate and soil data come from the ERA5 and ERA5-Land reanalyses, not field measurements. Gaps in the flow records were filled with a machine learning method.

**Findings.** The annual climate index dried significantly at nearly all stations. Annual streamflow drought showed no significant trend at any of them.

Soil moisture fell in between. The shallow layer (7 to 28 cm) had no significant annual trend, the middle layer dried at some stations, and the deep layer (100 to 289 cm) dried at most.

Climate drying was strongest in spring and summer. Summer streamflow became drier at some Moroccan stations but wetter in parts of eastern Algeria and Tunisia.

Month to month, streamflow drought followed recent weather more than deep soil water:

- **Climate index:** correlations of 0.36 to 0.44
- **Shallow soil:** median correlations of about 0.28 to 0.35
- **Deep soil:** about 0.12 to 0.15

Links with climate were strongest in winter, early spring and late autumn, and weakest in August and September. Groundwater and other storage may matter more in those dry months.

The authors warn against reading the flat streamflow trend as low sensitivity to drought. Storage, reservoirs, pumping and irrigation may all mask the climate signal.

**Caveat.** The stations mostly represent small and medium catchments, not the large dammed rivers of the region.

![Five maps of North Africa showing annual trends in climate, streamflow and soil moisture drought indices at 48 stations](figures/07-fig3.png)

*Figure 3 from Boudiaf et al. (2026). Red triangles mark significant drying. They cover the climate (SPEI) and deep soil (L4) maps but are absent from the streamflow (SSI) map. License: CC BY-NC.*

[Paper](https://doi.org/10.1002/joc.70693) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7532802598618451968)

### 8. Distant droughts help predict soil and vegetation drought, but not runoff
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7537160073849159680 -->
<!-- doi: 10.1029/2026gl125778 -->
<!-- type: paper -->

> **+0.16** mean skill gain (AUC) for soil moisture drought from adding remote drought signals

**Sudhanshu Kumar and Di Tian of Auburn University published a paper in *Geophysical Research Letters* (2026) on whether drought in one region helps predict drought in another some weeks later.**

**Summary.** Some droughts develop within weeks and leave little time to respond. Local soil moisture already carries some predictive information. The authors asked whether drought elsewhere adds more.

They built weekly drought records for the contiguous United States for 1982 to 2024. These cover the climatic water balance, modeled root-zone soil moisture, modeled runoff and satellite vegetation greenness. An event-matching method found where drought in one cell tended to precede drought in another. Simple classifiers were then tested on the last 20% of the record, with and without signals from cells at least 300 km away.

**Findings.** Within the same cell, soil moisture drought followed climatic drought by 1 to 4 weeks where the link was strongest. Between regions, vegetation drought often peaked 8 to 12 weeks after soil moisture drought. The central United States and Great Plains often acted as sources, with the Midwest and East on the receiving end.

The value of remote signals depended on the type of drought. Skill is given as AUC, where 0.5 is chance and 1 is perfect:

- **Soil moisture:** mean AUC rose by 0.16, or 28.6%, to 0.72 with signals at least one week old. The gain shrank to 0.03 at seven weeks.
- **Vegetation:** the gain was smaller but lasted. AUC was still about 0.04 higher with signals more than 10 weeks old.
- **Runoff:** the change was between about −0.01 and 0.02.

Local climate and soil moisture may already hold most of the useful information about runoff. This applies to modeled runoff in single grid cells, not to flow in large or regulated rivers.

**Caveat.** The links show timing, not cause, and two regions may simply share the same weather. The lags are also not true forecast lead times, because droughts were identified in hindsight.

![Maps and line charts of the skill added by remote drought signals for soil moisture, runoff and vegetation drought at different lags](figures/08-fig4.png)

*Figure 4 from Kumar and Tian (2026). In the bottom row, the gap between solid (with remote signals) and dashed (local only) lines is the added skill. License: CC BY.*

[Paper](https://doi.org/10.1029/2026GL125778) · [Code and data](https://doi.org/10.17605/OSF.IO/BKH98) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7537160073849159680)

### 9. Hot weeks filled 25% of dry periods in the 2010s
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543152512699191296 -->
<!-- doi: 10.5194/esd-17-2029-2026 -->
<!-- type: paper -->

> **8.3% to 25.0%** rise in the global median share of dry-period weeks that were hot, 1980s to 2010s

**Josephin Kroll and colleagues, from the University of Freiburg, published a paper in *Earth System Dynamics* (2026) on what heats the land surface during dry periods.**

**Summary.** Sensible heat flux, the energy that warms the air directly, rises in two ways. More net radiation can reach the surface, or less of that energy can go into evaporation. It was unclear which one matters more as an event develops.

The authors used weekly global data for 1980 to 2019: ERA5 and ERA5-Land reanalysis, plus observation-based surface fluxes from GLEAM. Dry periods were set by soil moisture percentiles in each grid cell, and hot weeks by the 95th temperature percentile. They examined week-to-week changes at heat onset and during persistence.

**Findings.** The share of hot weeks rose in about a third of the regions studied, and most strongly in humid climates. Long-term trends in temperature and soil moisture explain most of this. When thresholds were reset for each decade, the median rose only from 13.6% to 16.7%.

- **Heat onset:** sensible heat flux increased in 32 of 42 regions. Radiation was the main driver in places such as northern Europe. In central North America and eastern Europe, radiation changed little and falling evaporation dominated.
- **Heat persistence:** weekly changes were up to 70% smaller, so the flux mostly stayed near the level reached at onset. In Madagascar and parts of southern Africa and South America it rose further, by at least 5% of its long-term mean, as evaporation declined.

From the 1980s to the 2010s, the jump in sensible heat at onset grew stronger in humid, transitional and semi-arid regions. Arid regions showed no clear trend. Sensible heat was the larger warming term in most regions, but warm air carried in by wind mattered as much or more in parts of the northern mid-latitudes and Asia.

**Caveat.** The percentile method can select seasons when plants are dormant, so the authors think the role of evaporation may be underestimated.

![Four world maps, one per decade, showing the share of hot weeks in dry periods darkening from the 1980s to the 2010s](figures/09-fig3.png)

*Figure 3 from Kroll et al. (2026). The darkening is strongest in the tropics, especially South America. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/esd-17-2029-2026) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543152512699191296)

### 10. A free gallery pairs 100 chart types with Python and R code
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543156823500066816 -->
<!-- type: tool -->

> **100** example charts, each with a Python and an R script

**Vipin Kumar Oad released an open-source gallery of scientific charts on GitHub.** It covers everyday plots, statistics, hydrology, climate and illustrative maps. Each example has a sample data file, a preview image and a short README, so you can swap in your own data and run it.

All the sample data are synthetic. The Python scripts use Matplotlib, NumPy, pandas and SciPy, and most of the R scripts use base R. The README warns that the R scripts have not generally been run and checked, so test those before relying on them. The code is under the MIT license, according to the post.

[Code](https://github.com/vipinoad/Scientific-Data-Visualization-Python-R) · [Gallery](https://vipinoad.github.io/Scientific-Data-Visualization-Python-R/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543156823500066816)

### 11. Rain leads recharge near the Zishui estuary; contaminants track other sources
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543400576290705408 -->
<!-- doi: 10.1016/j.ejrh.2026.104215 -->
<!-- type: paper -->

> **43% to 59%** mean rainfall share of shallow recharge across three model versions

**Pengyu Fu, of China University of Geosciences and Ocean University of China, and colleagues published a paper in *Journal of Hydrology: Regional Studies* (2026) on what recharges a shallow aquifer in Hunan Province, China.**

**Summary.** The Zishui River runs from hills to a farmed plain beside Dongting Lake, in a basin with a long history of mining. Its shallow aquifer can receive rain, river water, irrigation return flow and water from a deeper confined aquifer.

The authors sampled 65 shallow wells, five deep wells and three river sites. They used end-member mixing analysis, which estimates how much each source contributes to a sample from its chemistry. They chose seven tracers after t-tests showed which ones differed between water types.

**Findings.** Rain was the largest source on average, but its share fell downslope, from about 90% at higher altitudes to around 50% lower down.

- **Confined groundwater:** rarely reached the shallow aquifer in the hills. It supplied roughly 10% to 50% across the plain, and up to 60% to 70% along one cross-section.
- **Surface water:** under 20% in the hills and 0% to 40% in the plain.
- **Recharge altered by people:** generally under 20%, and higher near towns in the hillocks. The abstract cites up to 60% in transition zones, but the paper's map of this source tops out at 30%.

Water quality followed the same pattern. Rain-fed areas renew quickly and had better water. A larger confined share went with more arsenic and molybdenum, which the authors attribute mainly to rock and long residence time. A larger surface water share went with cobalt, selenium, silver and cadmium, metals linked to mining and smelting. Human-altered recharge went with nitrate, chloride and sulfate. These are correlations, not traced pathways.

**Caveat.** The shares are relative tendencies, not exact fractions. Replacing single-sample sources with averages cut the mean rain share from 59% to 43% and raised surface water from 17% to 32%. The authors had no independent way to verify the results.

![Block diagram of hills and plain with arrows showing which recharge source dominates the shallow aquifer in each part](figures/11-fig11.png)

*Figure 11 from Fu et al. (2026). Rain (EM1) dominates in the hills and confined groundwater (EM2) in the low discharge area. EM3 is surface water and EM4 is human-altered recharge. License: CC BY 4.0.*

[Paper](https://doi.org/10.1016/j.ejrh.2026.104215) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543400576290705408)

### 12. An essay argues that picking the question will matter most in science
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543427491814764544 -->
<!-- type: news -->

**Duc Hoang published a short essay called "The Future of Science is Art".** It starts from an 1888 letter in which Anton Chekhov separates solving a problem from stating it correctly, and says only the second is required of an artist.

Hoang's argument is that AI is making much of the technical work cheaper, so more of a scientist's value will come from choosing what is worth asking. A machine can check whether a theorem is true, but not whether it was worth proving. The essay compares this with photography: cameras made good pictures easy, yet two people on the same street still come back with different ones. Hoang expects experiments to stay the bottleneck for the foreseeable future. It is a five-minute read.

[Essay](https://duchstf.github.io/future-of-science-is-art.html) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543427491814764544)

### 13. A fan charts the Wheel of Time book series by the numbers
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543415673855827968 -->
<!-- type: news -->

**Kevin Klein published an updated data analysis of the Wheel of Time fantasy series.** Klein built the dataset about 10 years ago to learn data visualization in R with ggplot2. An earlier version ran on the Barnes & Noble science fiction and fantasy blog, which has since closed.

The new version is an interactive page. It is a fun example of taking a dataset you care about and returning to it with better skills, and a good one to borrow from if you teach plotting.

[Interactive page](https://www.kckdata.com/wheel-of-time) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543415673855827968)

### 14. Warming could lengthen extreme droughts at Japan's hydropower rivers
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543754471311310848 -->
<!-- doi: 10.1016/j.ejrh.2026.104282 -->
<!-- type: paper -->

> **1.7 times** the present 50-year drought duration, projected under 4 K of warming

**Masamichi Ohba, of Japan's Central Research Institute of Electric Power Industry, and colleagues published a paper in *Journal of Hydrology: Regional Studies* (2027) on how warming could change river flow and drought.**

**Summary.** Japan's rivers range from snowmelt-fed basins on the Sea of Japan side to rain-fed basins on the Pacific side.

The authors simulated 451 hydropower-related sites across Honshu, Shikoku and Kyushu with a 1 km runoff model. The climate input was a 5 km regional ensemble for the present and for worlds 2 K and 4 K warmer than pre-industrial, with 372 years each. Sites were grouped into six seasonal flow regimes. A drought was a run of days below the 3rd percentile of present-day daily flow.

**Findings.** In the simulated present climate, the 50-year drought lasts about 30 days at the median. It grew to about 40 days at 2 K and 50 days at 4 K, or 1.3 and 1.7 times the present length. Flood flows also rose in all six regimes, while annual mean flow tended to fall.

Two regimes stood out at 4 K:

- **Western Sea of Japan:** droughts lasted about 1.9 times as long. Less rain and snow added to the effect of earlier snowmelt.
- **Heavy-snow mountains:** about 1.8 times. March to June snowmelt fell by 34%, or about 160 mm, leaving less stored water for summer.

Evapotranspiration also increased in both. The simulations cannot separate the effect of each process.

Drought also became more common in August and September in the three Sea of Japan and heavy-snow regimes, and in December and January in the three rain-dominated ones. At 4 K, the late-summer increase ranged from 69% to 342% across six assumed patterns of ocean warming.

**Caveat.** Results at single sites are uncertain. The 95% range for the change in drought length was entirely above zero at 268 of 451 sites at 4 K, but only 134 at 2 K. The model also leaves out reservoirs and withdrawals.

![Box plots of 50-year drought duration in days and its relative change for six river regimes at 2 K and 4 K of warming](figures/14-fig7.png)

*Figure 7 from Ohba et al. (2027). In panel (b), the median change is above 1 in every regime and largest in Cluster 5, the western Sea of Japan. License: CC BY 4.0.*

[Paper](https://doi.org/10.1016/j.ejrh.2026.104282) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543754471311310848)

### 15. Where Phoenix would add greenery first depends on the indicator chosen
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543829435624407040 -->
<!-- doi: 10.1016/j.uclim.2026.103281 -->
<!-- type: paper -->

> **0.065** rank correlation between satellite surface temperature and modeled air temperature across Phoenix

**Mahin Rahman and colleagues published a paper in *Urban Climate* (2027) on how the choice of indicator changes where a city would add vegetation first.**

**Summary.** Cities plant vegetation to reduce heat and flooding, but there is no agreed way to decide where it should go. The authors asked whether common indicators point to the same neighborhoods, using Phoenix, Arizona as the test case.

They compiled 17 indicators: eight for heat, four for flooding, three for social vulnerability and two for existing vegetation. Each was summarized by census tract and scaled from 0 to 1. They then measured how similarly the indicators rank the tracts, using Spearman correlation. They counted how often each tract fell in the top 10%, and measured how much the indicators disagreed within each tract.

**Findings.** The type of heat measure matters. Surface temperature from Landsat and modeled air temperature at 2 m rank the tracts almost independently, with a correlation of 0.065. The open desert in the north is one example, with hot ground but relatively cool air.

That choice affects who is prioritized. This air temperature correlates at 0.67 with a heat vulnerability index, against 0.44 for surface temperature and 0.23 for mean radiant temperature, which reflects sunlight and heat from surrounding surfaces.

Flood indicators disagree too. Regulatory flood zones from the Federal Emergency Management Agency correlate at only 0.233 with flood area from the Fathom model. Paved (impervious) cover correlates negatively with all three flood-map measures, from −0.230 to −0.268. Planning by floodplain would therefore favor different places than planning by pavement.

Other indicators overlap. The two vegetation measures correlate at 0.614, and the two composite vulnerability indices at 0.804. Tracts flagged most often cluster in south and southwest Phoenix, where several concerns overlap. The authors advise cities to define the benefit they want first, then pick indicators that match it.

**Caveat.** The count of top-10% flags is not balanced across categories. Heat supplies eight of the 17 indicators, so it has more chances to raise a tract's total. The authors call it a screening tool, not a sole basis for choosing sites.

Open Figure 5 in the paper, whose caption says it shows the priority count across Phoenix census tracts, with higher values for tracts in the top 10% on more indicators.

[Paper](https://doi.org/10.1016/j.uclim.2026.103281) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543829435624407040)

### 16. Panelwise builds publication figures and keeps the data behind them
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543803056401031168 -->
<!-- type: tool -->

**Manu Ben-Johny released Panelwise, a free desktop app for making multi-panel scientific figures.** It runs on Windows, macOS and Linux. You lay out a page at a real journal column width, then fill each panel with a graph, a recording, an image or a drawing. The data and statistics behind each panel stay in the same project file.

It includes t tests, ANOVA, mixed-effects models and curve fitting, and it exports SVG, PDF, EPS, PNG and TIFF. Many features target biology labs, but the graph and layout tools are general. It was built with help from Claude on top of the open-source SigCurve project, and Ben-Johny calls it a work in progress. The app is not yet signed, so your computer will ask you to confirm the first time you open it.

[Code and download](https://github.com/manubenjohny/panelwise) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543803056401031168)

### 17. Deeper root uptake raises modeled storage loss under warming
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544113113705533440 -->
<!-- doi: 10.1088/2515-7620/aebaf4 -->
<!-- type: paper -->

> **16.5% vs 8.0%** extra wet-year summer storage loss from warming, with and without deeper root uptake

**Ashley DeFrates and colleagues, from Princeton University, published a paper in *Environmental Research Communications* (2026) on how root water uptake settings change a model's response to warming.**

**Summary.** Field studies show that plants draw on deeper water when shallow soil dries. Many models miss this. It matters in the Upper Colorado River Basin, where groundwater supplies up to half of streamflow.

The authors ran ParFlow-CLM, which links groundwater, surface water and land surface processes, at 1 km resolution. The site was the 1,883 km² East Taylor Watershed in the Gunnison River Basin. They compared two settings. The default stops transpiration when the top soil layer falls below the wilting point. The alternative shifts uptake to any layer that still has water, down to 7 m. Each was run for a wet year (2017) and a dry year (2018), with and without 1.5 °C of warming, giving eight simulations.

**Findings.** Warming raised July to September transpiration and storage loss in every case. Both effects were larger when roots could use deeper water.

- **Storage loss, wet year:** warming added 2.9 mm (16.5%) with deeper uptake and 1.4 mm (8.0%) with the default.
- **Storage loss, dry year:** it added 6.2 mm (10.3%) and 4.7 mm (8.3%).
- **Transpiration, dry year:** it rose 6.8% with deeper uptake and 5.8% with the default.

The depth of uptake explains the gap. With the default, less than 30% of summer transpiration came from below 40 cm in any scenario. With the alternative, more than half did in the warm, dry case, which the authors say is closer to field evidence.

Without warming, the two settings differed in transpiration by 0.5% in the wet year and 2.4% in the dry year. Annual outflow fell by about 3% with warming, similarly under both settings.

**Caveat.** The warming was uniform, and the runs leave out the effect of higher carbon dioxide on plant water use. They test model behavior and are not a forecast for the basin.

![Maps and bar chart of summer storage change with warming for two root uptake settings in wet and dry years](figures/17-fig4.png)

*Figure 4 from DeFrates et al. (2026). Dry-year losses are far larger, but the wet year shows the widest gap between settings in percentage terms. License: CC BY 4.0.*

[Paper](https://doi.org/10.1088/2515-7620/aebaf4) · [Code/Data](https://github.com/ardefrates/pf_clm_EastTaylor) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544113113705533440)

### 18. A chemist shares seven small tools built with Claude Code
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543960805084401664 -->
<!-- type: tool -->

**Michael Cass released first versions of seven tools that had sat on a wish list for years.** They include chemical structure drawing inside Jupyter and ONLYOFFICE, a predictor that suggests solvents for a molecule, and a builder that makes slide decks from Jupyter notebooks. A project definition coach turns a vague goal into a testable one. A toy model lets you explore taxes and a Universal Basic Income in the UK.

Cass describes the tools as largely "vibe coded" and says the code has not been reviewed in detail. Check any results before you rely on them.

[Code](https://github.com/MaJiCSU) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543960805084401664)

### 19. A flood frequency method for north central US rivers that change
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7543730743621959681 -->
<!-- doi: 10.1061/jhyeff.heeng-6696 -->
<!-- type: paper -->
<!-- no-figure: full text was not available, entry is from the abstract -->

> **5** stream gauges used to demonstrate the method, from a nine-state study area

**Nancy A. Barth and colleagues from the US Geological Survey published a paper in *Journal of Hydrologic Engineering* (2027) on estimating flood frequency when conditions shift over time.**

US federal guidelines for flood frequency, known as Bulletin 17C, assume that flood behavior does not change over the record. Many records in the north central US show trends, abrupt shifts, or clusters of flood-rich and flood-poor years.

The authors describe a framework that lets the flood distribution vary with time. It models annual peak flow using monthly water-balance model data averaged over the basin, a time index, or both. Simulation with a two-parameter gamma distribution then gives flood estimates and their uncertainty for water year 2020.

They report good performance, compared with the stationary approach, for records that combine these changes with unusually low floods, which can distort estimates of the largest ones. The abstract gives no error figures.

Based on the abstract.

[Paper](https://doi.org/10.1061/jhyeff.heeng-6696) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7543730743621959681)

### 20. A plug-in brings the Prithvi satellite model into NVIDIA GeoNeMo
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544537078961856512 -->
<!-- type: tool -->

**The developer of the GitHub account mashrekur released geonemo-pack-prithvi, which adds the NASA and IBM Prithvi-EO-2.0 model to NVIDIA's GeoNeMo.** GeoNeMo gives AI agents the tools to work with geospatial data. It ships with the Clay and Nemotron packs for making embeddings, which are compact numerical summaries of an image, but had none for Prithvi.

The pack streams NASA's Harmonized Landsat Sentinel-2 images from Microsoft Planetary Computer without a login, or reads your own files. It returns 1,024-number embeddings and keeps the image date and location as inputs, which the README says some standard pipelines can silently skip. It runs on your own GPU, with a CPU option for small tests, and uses the Apache 2.0 license.

[Code](https://github.com/mashrekur/geonemo-pack-prithvi) · [Archive](https://doi.org/10.5281/zenodo.25827187) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544537078961856512)

### 21. Explore AlphaEarth satellite embeddings without downloading them
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544809052279652352 -->
<!-- type: tool -->

**Fitsume Teshome Wolkeba released a free Google Earth Engine app for exploring AlphaEarth embeddings.** These are yearly 64-band summaries of the land surface made by a Google DeepMind model. They are hard to look at directly, and a local copy takes terabytes.

In the app you draw a box, then compare the embeddings across places and years. You can screen for a surface feature and get a rough estimate of how many square kilometers changed each year. Wolkeba calls it a lightweight sandbox for testing ideas before building a full workflow. We relied on the post because the archive page blocked our request.

[App](https://ee-fitsumeteshome.projects.earthengine.app/view/alphaearth-foundation-model-embedding--box-explorer) · [Archive](https://zenodo.org/records/25069335) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544809052279652352)

### 22. France plans a recharge network from 351 existing lysimeters
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7544864185164423170 -->
<!-- doi: 10.5194/egusphere-2026-5490 -->
<!-- type: paper -->

> **351** lysimeters at 28 existing sites could join the French recharge network

**Antoine Sobaga and colleagues, from the Université de Lorraine and partner institutes, posted a preprint on EGUsphere (2026) on building a national lysimeter network to monitor groundwater recharge.**

**Summary.** Recharge is hard to observe directly. Lysimeters, which collect the water draining from the bottom of a soil column, are one of the few tools that can do it. Each one reflects only its own soil, plants and weather, so a national picture needs many.

The authors surveyed the literature to see what exists and which designs suit recharge. They then tested the planned network, FlyNet, with 109 annual values from 55 lysimeters at seven French sites, for 2015 to 2023.

**Findings.** The survey found 2,709 lysimeters at 253 sites in 42 countries. About 75% are deeper than 0.6 m and larger than 0.25 m², the authors' minimum for representing recharge. France has 540, of which 464 pass. Most were installed to study pollution, not water quantity. The authors know of only one earlier national network built for recharge, New Zealand's, with 25 sites.

The French devices differ widely, yet their data look coherent. One curve relating annual recharge to precipitation explained 69% of the variance across all sites. Grouping by plant cover and depth raised this to as much as 82%, although crop plots as a group reached only 55%.

Median observed recharge ranged from 46 to 483 mm a year, broadly in line with SIM2, the model used to track water conditions in France. The model was smoother than the observations and understated some wet and dry extremes, such as the high recharge of 2018 in the northeast and southwest.

Two sites with long daily records show how monitoring could work. In 2025-2026, recharge started late and stopped by mid-March, which could have given an early drought warning.

**Caveat.** With mixed devices, it will be hard to separate the effects of instrument, soil, plants and weather. Few sites can send data in near real time today. The preprint has not completed peer review.

![Line charts of observed and simulated annual recharge at seven French sites in four regions](figures/22-fig6.png)

*Figure 6 from Sobaga et al. (2026). Observed recharge (solid) swings more than the SIM2 model (dashed) at the north and southwest sites. License: CC BY 4.0.*

[Paper](https://doi.org/10.5194/egusphere-2026-5490) · [Data](https://doi.org/10.24396/ORDAR-211) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7544864185164423170)

## Keep up this week

### 23. Human activity mostly changed the size of US drought trends, not direction
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300968544362459137 -->
<!-- doi: 10.1016/j.jhydrol.2025.132908 -->
<!-- type: paper -->

> **2,550** US river basins compared for streamflow drought, 246 of them near natural

**Sara Alonso Vicario and colleagues, from Arizona State University, published a paper in the *Journal of Hydrology* (2025) on how streamflow droughts differ between natural and human-impacted basins in the contiguous United States.**

**Summary.** Most drought studies use natural basins because climate and human effects are hard to separate. The authors instead compared 246 natural basins with 2,304 affected by farming, cities, dams or a mix. A day counted as drought when flow was at or below its 20th percentile. For each year they computed duration in days and deficit, the missing water in mm.

They used random forest models with 42 candidate factors to explain differences between places for 2001 to 2020. They then tested trends for 1980 to 2020 and compared natural basins with impacted ones within 160 km.

**Findings.** Climate explained most of the differences between places, in both natural and impacted basins. Human factors were not strong predictors. The models explained deficit better than duration: R² on test basins was 0.90 for deficit and 0.57 for duration. The abstract quotes the higher training scores, 0.95 and 0.82.

About 18% of basins had a significant trend in duration and 14% in deficit, allowing for year-to-year correlation. Decreases outnumbered increases by about two to one for duration and three to one for deficit. Droughts eased in the Northeast, Midwest and Northern Great Plains, and grew in Utah, Colorado, Arizona and New Mexico.

Regulated basins had the most trends and natural basins the fewest. Among nearby pairs where both basins had significant trends, human activity mostly changed the size of the trend, not its direction. The exception was northern California, where drought days fell in regulated basins but rose in natural neighbors. In the Southwest, including the Colorado and Rio Grande basins, about half of the pairs with growing droughts had a steeper trend in the impacted basin. The authors suggest reservoirs and overallocated water as possible reasons.

**Caveat.** The paired comparison rests on few cases: 68 pairs for duration and 27 for deficit. No trend was significant under the strictest test, which allows for long natural cycles.

Open Figure 12 in the paper for maps of where impacted basins had weaker or stronger drought trends than their natural neighbors.

[Paper](https://doi.org/10.1016/j.jhydrol.2025.132908) · [Data](https://doi.org/10.4211/hs.48dd60fa723a4720ac66d580e4c19b9a) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300968544362459137)

### 24. Research tools worth saving, and what has changed since 2025
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300162955768176641 -->
<!-- type: tool -->

**Muhammad Muneeb shared a list of about 25 tools for researchers, sorted by task.** It covers references (Zotero, Mendeley, EndNote), notes (Obsidian, Notion, OneNote), writing (Overleaf, LaTeX) and finding papers (Litmaps, Connected Papers, ResearchRabbit, Scite, Keenious).

The post is from 2025, so here is what we found for a few of them now:

- **Zotero** announced version 11 on December 21, 2026.
- **ResearchRabbit** was rebuilt in October 2025 with Litmaps technology. It keeps a free plan and adds a paid one.
- **Litmaps** allows up to 100 articles per map on its free plan.
- **Evernote** limits its free plan to 50 notes and one notebook.

[Zotero](https://www.zotero.org/blog/) · [ResearchRabbit](https://www.researchrabbit.ai/pricing) · [Litmaps](https://www.litmaps.com/pricing) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300162955768176641)

### 25. Ranking storms before pairing them improves curve number runoff estimates
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7301226541290565633 -->
<!-- doi: 10.1061/jhyeff.heeng-6400 -->
<!-- type: paper -->

> **3,398** watersheds used to compare the two approaches

**Abderraman R. Amorim Brandão from the University of São Paulo and colleagues published a paper in the *Journal of Hydrologic Engineering* (2025) on how to estimate the curve number from measured rainfall and runoff.**

The curve number (CN) method is one of the most widely used ways to turn storm rainfall into runoff. One open question is how to pair the data. "Natural" data keep each storm with its own runoff. "Frequency-matched" data rank rainfall and runoff separately, then pair them by rank.

The authors compared both across 3,398 watersheds, using three calculation methods and two values of the initial abstraction ratio, the share of storage that fills before runoff starts.

Frequency-matched data gave higher CN values. The gap reached 15 units with the asymptotic method and 5 with least squares, while the handbook median method barely changed. Frequency matching improved runoff estimates with every method, and least squares was the most accurate. A ratio of 0.05 worked better than 0.2, especially with frequency matching. Based on the abstract.

[Paper](https://doi.org/10.1061/jhyeff.heeng-6400) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7301226541290565633)

### 26. Population growth outweighs climate in future global flood exposure
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7300955197860691969 -->
<!-- doi: 10.1038/s41467-025-56654-8 -->
<!-- type: paper -->

> **76.8%** of the projected rise in flood exposure by 2100 comes from population change

**Justin Rogers and colleagues, from the company Jupiter Intelligence, published a paper in *Nature Communications* (2025) on how climate and population change affect global flood exposure.**

**Summary.** More people will live with flood risk this century, but the shares due to climate and to population were unclear when river, rain and coastal floods are counted together. The authors built a global model of all three at 90 m resolution, with 10 m rain-flood modeling in parts of the United States and Europe.

They counted people living where the 100-year flood, which has a 1% chance each year, is deeper than 10 cm. The projections use one middle emissions scenario (SSP2-4.5) and the United Nations medium population projection. Rain, runoff and wind inputs come from global climate models (CMIP6).

**Findings.** Exposure rises from 1.6 billion people in 2020 to 1.9 billion in 2100. Population change accounts for 76.8% of the increase, climate change for 21.1%, and the two acting together for 2.1%. Because total population grows faster, the exposed share falls from 20.5% to 18.4%.

Flooded land grows only slightly, from 11.1% to 11.4% of the land surface. Coastal flooding has the largest relative increase in area, at 16.7%, against 4.8% for rain and 1.4% for rivers. Rivers still expose the most people, about 1.1 billion in 2020.

The regional pattern follows population. Exposure grows in sub-Saharan Africa, the Middle East and South Asia, and falls in eastern Asia and western Europe. In the poorest third of areas by GDP per person it rises 50%, and these areas hold 63% of exposed people by 2100. Urban exposure grows from 0.6 to 0.8 billion by 2050, then stays fairly constant.

**Caveat.** Flood defenses are included only for the United States, the Netherlands, France and parts of the United Kingdom and Germany, so river and coastal flooding may be overstated elsewhere. Population is assumed to keep its present pattern within each country. The authors note that some of the flood data is also used in Jupiter's products.

![Pie chart of contributions to 2100 flood exposure above three world maps of climate, population and joint effects](figures/26-fig6.png)

*Figure 6 from Rogers et al. (2025). Population change (c) raises exposure across Africa and lowers it in China. Color scales differ between maps. License: CC BY-NC-ND 4.0.*

[Paper](https://doi.org/10.1038/s41467-025-56654-8) · [Data](https://doi.org/10.6084/m9.figshare.26980498) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7300955197860691969)

### 27. A reminder that nobody masters every part of writing a thesis
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7301221957386063872 -->
<!-- type: news -->

**Muhammad Muneeb shared what helped while writing a PhD thesis.** Muneeb names three strengths: setting realistic goals, finding a writing routine that works, and seeking feedback to improve the draft.

The other half of the advice is about letting go. Believing that everything had to be done perfectly caused unnecessary stress. Muneeb suggests being honest about your strengths and working with other people to fill the gaps.

[LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7301221957386063872)

### 28. A two-hour practical tour of AI chat tools by Andrej Karpathy
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7301197684176994304 -->
<!-- type: tool -->

> **2 h 11 min** video, free on YouTube

**Om Nalinde recommended "How I use LLMs", a February 2025 video by Andrej Karpathy, a co-founder of OpenAI.** It is made for a general audience and shows how Karpathy uses these tools day to day.

The video starts with what happens behind a ChatGPT conversation, then covers choosing a model and when a "thinking" model helps. Later parts show web search, deep research, file uploads, running Python for data analysis, voice, images, memory and custom GPTs. Some product details will have changed since it was recorded, but the chapter list makes it easy to jump to the part you need.

[Video](https://www.youtube.com/watch?v=EWvNQjAaOHw) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7301197684176994304)

### 29. Mean flood duration in Vermont rivers follows a power law
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7302306420673134592 -->
<!-- doi: 10.1029/2023wr037022 -->
<!-- type: paper -->

> **31 of 33** gauges where a power law beat exponential decay for mean flood duration

**K. S. Lawson and colleagues from the University of Vermont published a paper in *Water Resources Research* (2025) on estimating how often a river stays above a given flow for a given time.**

**Summary.** Flood statistics usually describe the peak. Erosion, damage and floodplain ecology also depend on how long the water stays high. The authors adapted an earlier method into a Duration-Over-Threshold model. It combines how often flow exceeds a threshold with how long it stays above it.

They used 15-minute flow records of 31 to 34 years from 33 US Geological Survey gauges in Vermont. Drainage areas ran from 8 to 6,870 km². At each gauge they extracted flood events at 30 thresholds. They then linked the parameters to basin traits at 26 gauges, for use at ungauged sites.

**Findings.** Mean duration falls as the flow threshold rises, and a power law describes that better than the exponential curve used before. The average root mean squared log error was 2.7 against 4.9. At a single threshold, durations roughly followed an exponential distribution.

The model can then identify equally rare events. At one example gauge, exceeding 180 m³/s for 15 minutes is as rare as exceeding 65 m³/s for a full day.

Drainage area, main channel slope, and soil depth and type best predicted the duration parameters. Floods tended to last longer in larger basins and less long in steep ones.

Predictions for ungauged sites were uneven. When each gauge was left out in turn, R² was 0.918 for the power law intercept and 0.709 for its slope. Yet errors in the 10-year duration above bankfull flow ranged from 1% to 150%, with a median of 46%. The two worst gauges sit below large lakes and wetlands.

**Caveat.** Snowmelt and rain floods were pooled, which the authors say biases durations upward at low thresholds. The model targets floods more frequent than once in 10 years, and dam regulation broke the power law at three gauges.

![Scatter plot of 10-year bankfull exceedance duration against drainage area on log axes, with points colored and sized by channel slope](figures/29-fig9.png)

*Figure 9 from Lawson et al. (2025). Duration rises with drainage area, and the longest durations are on the gentlest slopes. License: CC BY-NC-ND.*

[Paper](https://doi.org/10.1029/2023wr037022) · [Code](https://github.com/sclaw/duration-over-threshold) · [Data](https://www.hydroshare.org/resource/24a49e928ada4a09b8eb5e1e984a1af8/) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7302306420673134592)

### 30. Forecast-based reservoir releases cut simulated flood peaks at an Indian levee
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7303100529939779585 -->
<!-- doi: 10.1016/j.watres.2025.123443 -->
<!-- type: paper -->

> **21%** average cut in peak flow depth at the critical levee, across five floods

**Ashrumochan Mohanty and colleagues published a paper in *Water Research* (2025) on running a reservoir to protect a levee downstream.**

**Summary.** Releasing water before a flood makes room in a reservoir, but it wastes water if the flood never comes. Longer forecasts help, yet their errors grow with time. The authors tested one approach at the Rengali reservoir on the Brahmani River in eastern India.

They forecast inflow 1 to 10 days ahead with a version of the SWAT river basin model, and an LSTM corrected its errors. An optimizer then set releases using hedging rules, which balance current flood risk against expected risk. The one-stage rule allocates flood storage in a single step. The two-stage rule first splits storage between nearer and later forecast periods, then refines the nearer part. Each rule ran with and without HEC-RAS 2D, a river model that adds rainfall and side inflow below the dam.

**Findings.** The two-stage rule with the river model did best. Over five floods from 2017 to 2021, it lowered peak flow depth at the Jenapur levee section by 21% on average compared with observed peaks. Peak releases from the reservoir fell by 40% on average.

The two-stage rule alone cut peak depth by 11%, and the one-stage rule with the river model by 12%.

Average overtopping risk for high flows in the 2017 to 2021 monsoons fell from 27.97% to 5.68%. The paper reports this as a 22.28% reduction, but it is a drop in percentage points. No case stayed in the high-risk class (above 60%), against four or five cases for each of the other three versions.

Longer forecasts helped only up to a point. In two floods tested with 6- to 10-day forecasts and the river model, the cut in peak depth was largest at 8 days for the two-stage rule and 7 for the one-stage rule. The best version also raised estimated hydropower by 6.50%, the smallest gain of the four.

**Caveat.** These are simulations of past floods at one reservoir, not real operation. Inflow forecast bias also grew from 14.08% at one day to 46.83% at ten days.

Open Figure 8 in the paper, whose caption says it shows Rengali releases and Jenapur flow depths under all four versions for five historical floods.

[Paper](https://doi.org/10.1016/j.watres.2025.123443) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7303100529939779585)

### 31. AnswerThis drafts literature reviews, but the free plan is small
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7302718701328306176 -->
<!-- type: tool -->

> **10** basic questions in total on the free plan

**Muhammad Muneeb shared a walkthrough of the editor in AnswerThis, an AI tool for literature reviews.** You enter a topic, choose filters such as journal quality and date, and it builds an outline with citations. You can then edit the draft by hand or ask the AI to reword it.

The company says it searches more than 300 million papers and links each claim to its source passage. The free plan covers 10 basic questions for the life of the account. Paid academic plans start at $14 a month, billed yearly. Muneeb's post uses a referral link, so the link here goes to the plain site. Check every citation yourself before you use it.

[Site](https://answerthis.io) · [Pricing](https://answerthis.io/pricing) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7302718701328306176)

### 32. Sequence-to-sequence LSTM improves eight-hour street flood forecasts
<!-- post: https://www.linkedin.com/feed/update/urn:li:activity:7304714642558238722 -->
<!-- doi: 10.1016/j.jhydrol.2025.132697 -->
<!-- type: paper -->

> **8 of 8** hourly lead times where the sequence model had lower mean absolute error

**Binata Roy and colleagues, from the University of Virginia and the Thomas Jefferson National Accelerator Facility, published a paper in *Journal of Hydrology* (2025) on forecasting street flooding with fast surrogate models.**

**Summary.** Norfolk, Virginia, often has shallow street floods from rain and high tide. A detailed hydraulic model, TUFLOW, can simulate them but needs about 4.5 to 6 hours per storm on graphics processors. A surrogate is a fast model trained to imitate it.

The authors compared a standard LSTM with a sequence-to-sequence (seq2seq) LSTM, which encodes the whole input series and then decodes the whole forecast. Both predicted hourly water depth on 22 flood-prone streets, up to 4 or 8 hours ahead. Inputs were rainfall, tide, recent water depth and three terrain measures. Training used 16 storms from 2016 to 2018; testing used four others.

**Findings.** In the 8-hour setup, average root mean square error across lead times was 0.0226 to 0.0319 m for seq2seq and 0.0268 to 0.0373 m for the LSTM. Average NSE was 0.545 to 0.695 against 0.541 to 0.653. Those averages leave out cases with negative or undefined NSE, such as streets that stayed dry.

In the 4-hour setup the two were close. The standard LSTM was better one hour ahead, and it had the higher average NSE at every lead time except three hours.

The sequence model helped most with deeper water. For depths of at least 0.3 m, its average F1 score, which balances missed floods and false alarms, was 0.693 to 0.829 in the 8-hour setup. The LSTM scored 0.630 to 0.796. Both models increasingly underpredicted depth at longer lead times.

Once trained, either model took at most 0.35 seconds per storm. TUFLOW's runtime covers the full model area, so the two are not directly comparable.

**Caveat.** The "truth" here is TUFLOW output, not measured street depth. The tests also assumed perfect knowledge of future rain and tide, and of current water depth on each street.

![Box plots and radar charts of F1 score for LSTM and seq2seq LSTM at lead times of one to eight hours and three flood depths](figures/32-fig10.png)

*Figure 10 from Roy et al. (2025). In the lower row, the sequence model (red) stays outside the LSTM (blue) for depths of 0.2 m and above. License: CC BY 4.0.*

[Paper](https://doi.org/10.1016/j.jhydrol.2025.132697) · [Code](https://github.com/br3xk/LSTM-and-seq2seq-LSTM-surrogate-models-for-street-scale-flood-forecasting) · [Data](http://www.hydroshare.org/resource/e5d6d32a320f4bcca679e0bf388c2bcc) · [LinkedIn post](https://www.linkedin.com/feed/update/urn:li:activity:7304714642558238722)
