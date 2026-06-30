# Paris heat analysis (1940–2025)

 Source: ERA5 analysis, central-Paris grid cell, daily Tmax/Tmin via the free
[Open-Meteo archive API](https://open-meteo.com/en/docs/historical-weather-api).
Capped at 2025 so every decade is complete years (partial 2026, the event
that prompted this, is excluded).

## Run

```sh
sh fetch_data.sh        # refresh data/paris_daily.json (network); cached copy ships
python3 make_plots.py   # render both figures into figures/
```

Only dep is `matplotlib`.

## Findings

### Exposure is up (frequency, not volatility)

![Hot-day frequency](figures/01_hot_day_frequency.png)

≥35°C summer days went from ~0.4 to ~2.3 per summer (1940s → 2020s); the
whole hot-day distribution shifts up. Day-to-day volatility, by contrast,
is flat: the weather did not get jumpier, the peaks got higher.

### The actionable one: overnight heat

![Tropical nights](figures/02_tropical_nights.png)

Tropical nights (Tmin ≥ 20°C) are the variable that tracks the death tolls
(2003, 2026), not the afternoon peak: no overnight recovery is what kills.
Up ~35× off the 1960s. The lever is night-time cooling (ventilation,
thermal mass, cooling centres open overnight), not more daytime AC.


