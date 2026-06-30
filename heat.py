# Paris daily-temperature metrics (ERA5 via Open-Meteo, 1940-2025).
# Shared loader + the two metrics the figures use. Every analysis caps at
# 2025 so decades stay complete years; partial 2026 (the event that started
# the dig) is excluded on purpose.
import json
import datetime as dt
from collections import defaultdict

DATA = "data/paris_daily.json"
END_YEAR = 2025		# last complete year; 2026 is partial -> dropped
JJA = (6, 7, 8)		# meteorological summer


def load(path=DATA):
	# parallel rows of (date, tmax, tmin); Nones dropped pairwise
	d = json.load(open(path))["daily"]
	cols = zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"])
	out = []
	for s, tx, tn in cols:
		date = dt.date.fromisoformat(s)
		if date.year > END_YEAR or tx is None or tn is None:
			continue
		out.append((date, tx, tn))
	return out


def decade(y):
	return (y // 10) * 10


def hot_day_freq(rows, thresholds=(30, 32, 35)):
	# per decade: per-year average AND decade-total count of JJA hot days
	vals = defaultdict(list)
	years = defaultdict(set)
	for d, tx, _ in rows:
		if d.month in JJA:
			vals[decade(d.year)].append(tx)
			years[decade(d.year)].add(d.year)
	out = {}
	for dec, v in sorted(vals.items()):
		ny = len(years[dec])
		per_yr = {t: sum(1 for x in v if x >= t) / ny
			for t in thresholds}
		total30 = sum(1 for x in v if x >= 30)
		out[dec] = {"per_yr": per_yr, "total30": total30}
	return out


def tropical_nights(rows, thr=20):
	# per decade: nights/summer with Tmin >= thr (the mortality metric)
	vals = defaultdict(list)
	years = defaultdict(set)
	for d, _, tn in rows:
		if d.month in JJA:
			vals[decade(d.year)].append(tn)
			years[decade(d.year)].add(d.year)
	return {dec: sum(1 for x in v if x >= thr) / len(years[dec])
		for dec, v in sorted(vals.items())}
