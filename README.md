# ghana-temperature-climatology
Foundational exploratory data analysis (EDA) of climate data of Ghana since 1973, in jupyter lab environment. 

This is a foundational exploratory data analysis (eda) of climate data of Ghana from 1973, as my first attempt at data science. 
Data was obtained from open sources at https://www.ncdc.noaa.gov/cdo-web, inspired by the famous hottest month 
Global Climate Report April 2019 (https://www.ncdc.noaa.gov/sotc/global/201904). The goal was to obtain from historical records 
the hottest day, month, year and in what amounts in comparison with the conclusions reached in the global study among other facts.

Analysis followed the familiar pattern used in data science, such as data wrangling, EDA before concluding with visualisation. 
The project goes further to group the data according to the hydro-climatic zones of Ghana: Zone 1 - Coastal High Forest, 
Zone 2 - Coastal Savanna, Zone 3 - Deciduous Forest & Transition and Zone 4 - Northern Savanna, 
and compares it with the national average. This is done to investigate how the mean national temperature differs from the implicit 
sub climatic zones of Ghana.


## Main result
![NOAA stations and GMet yearly mean temperature, Ghana, 1973-2024](GhClimateEDA/Graphs/noaa_vs_gmet_publication.png)

- 2025 averaged 28.18 °C (GMet), 0.65 °C above the 1991-2020 average. The warmest year since 1991 is 2024, at 28.47 °C.
- GMet's figures show warming of 0.27 °C per decade over 1991-2025 (95% range 0.21 to 0.34).
- 17 NOAA stations, corrected for missing readings, follow GMet closely in the 18 well-covered years to 2024 (correlation 0.96).

## Interactive map and video
- [Interactive map](https://fnocansey.github.io/ghana-temperature-climatology/): change at each station since the 1970s, the normal year month by month, and the hottest day at each station (source: `docs/index.html`)
- [22-second video](docs/ghana_temperature_map.mp4) of the change since the 1970s

## How to run
Needs Python 3.13. From the project folder:

```
python -m venv .venv
.venv\Scripts\activate          (Windows; on Linux or Mac: source .venv/bin/activate)
pip install -r requirements.txt
jupyter lab
```

With Miniconda, use these instead of the first two lines:

```
conda create -n ghana-climate -c conda-forge --override-channels python=3.13
conda activate ghana-climate
```

Open the `GhClimateEDA` folder, then run either notebook from top to bottom:

| File | What it does |
|---|---|
| `Ghana Climate Data Analysis.ipynb` | The original 1973-2020 analysis, updated to run on current library versions. The results are unchanged. |
| `Ghana Temperature Current Status.ipynb` | Corrects for data gaps, checks against GMet, and gives the 2025 status, warming trend, 2026 estimate, the full record from 1973, zonal climatology and the hottest day at each station. |
| `update_data.py` | Refreshes `noaa_update.csv`, the NOAA station readings after 2020 (a copy downloaded on 28 December 2026 is included). Run it from `GhClimateEDA`, then rerun the current status notebook. |

## Note on the hottest year
The original analysis shows 1983 as the hottest year (30.19 °C). That figure rests on six readings from one station
(Kotoka) in April and May, so it is not a reliable yearly average. In the GMet record for 1991-2025, the warmest year is 2024 (28.47 °C).

## Check against GMet
Over the 18 well-covered years to 2024, the gap-corrected station series has a correlation of 0.96 with GMet's national
average (0.71 for the plain yearly average over all 34 years). The two agree less well in 2021, 2022 and 2024, and missing readings do
not fully explain it, so the warming trend and the 2026 estimate use GMet's figures only. The GMet yearly values were read
from Figure 3.3 of the report.

## Years before 1991 and climate zones
Yearly values for 1973-1980 and 1990 are estimates from the stations (typical error about 0.2 °C). 1981-1989 are left blank: most
stations have almost no readings, and Kotoka's daily averages for 1985-1989 are not reliable. Results by zone are in
`zone_monthly_climatology.csv` (normal year, 2009-2020) and `zone_period_means.csv` (change since the 1970s), in
`GhClimateEDA/data_weatherGH`.

## Data sources
- Station data: NOAA GHCN-Daily, 17 stations, https://www.ncdc.noaa.gov/cdo-web
- National yearly averages 1991-2025: Ghana Meteorological Agency, State of the Climate Report 2025,
  https://www.meteo.gov.gh/documents/12579/State_of_the_climate_Report_2025.pdf
