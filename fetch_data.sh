#!/bin/sh
# Paris daily Tmax/Tmin, ERA5 reanalysis via Open-Meteo (free, no key).
# Central Paris grid cell, 1940-2025, 100% coverage. Re-run to refresh.
curl -sS "https://archive-api.open-meteo.com/v1/archive?latitude=48.8566&longitude=2.3522&start_date=1940-01-01&end_date=2025-12-31&daily=temperature_2m_max,temperature_2m_min&timezone=Europe/Paris" \
	-o data/paris_daily.json -w "wrote data/paris_daily.json (%{size_download} bytes)\n"
