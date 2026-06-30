# Render the two figures for the Paris heat analysis into figures/.
# Run `python make_plots.py`. Reads the cached JSON via heat.py, caps at
# 2025 (complete years only). Source is ERA5 1940-2025 (clean coverage).
import matplotlib
matplotlib.use("Agg")  # headless; write files, no display
import matplotlib.pyplot as plt

import heat

ROWS = heat.load()
Y0, Y1 = ROWS[0][0].year, ROWS[-1][0].year
FIG = "figures"
plt.rcParams.update({
	"figure.dpi": 120, "font.size": 10,
	"axes.grid": True, "grid.alpha": 0.3,
})


def save(fig, name):
	fig.tight_layout()
	fig.savefig(f"{FIG}/{name}", bbox_inches="tight")
	plt.close(fig)
	print(f"  {FIG}/{name}")


def fig_hot_days():
	# per-summer hot-day frequency at 3 thresholds, plus decade totals
	hd = heat.hot_day_freq(ROWS)
	decs = list(hd)
	thrs = (30, 32, 35)
	w = 2.5
	fig, ax = plt.subplots(figsize=(9, 5))
	for i, t in enumerate(thrs):
		xs = [d + (i - 1) * w for d in decs]
		ys = [hd[d]["per_yr"][t] for d in decs]
		ax.bar(xs, ys, w, label=f">={t}C")
	ax.set_xlabel("decade")
	ax.set_ylabel("hot days per summer")
	# mark the incomplete trailing decade on its tick
	ax.set_xticks(decs)
	labels = [f"{d}\n(partial)" if d + 9 > Y1 else str(d) for d in decs]
	ax.set_xticklabels(labels)
	# total >=30C days per decade on a second axis (absolute counts).
	# only COMPLETE decades; the partial last decade would dip and
	# misread as a decline (the per-summer bars stay normalized)
	ax2 = ax.twinx()
	full = [d for d in decs if d + 9 <= Y1]
	ax2.plot(full, [hd[d]["total30"] for d in full], "k.-", lw=1.5,
		label="total >=30C days / decade")
	ax2.set_ylabel("total >=30C days in decade")
	ax2.grid(False)
	a, b = hd[Y0 // 10 * 10]["per_yr"][35], hd[2020]["per_yr"][35]
	ax.set_title(
		"Hot-day frequency, Paris JJA (per summer + decade total)\n"
		f">=35C: {a:.1f} -> {b:.1f} days/summer (1940s vs 2020s)")
	h1, l1 = ax.get_legend_handles_labels()
	h2, l2 = ax2.get_legend_handles_labels()
	ax.legend(h1 + h2, l1 + l2, loc="upper left")
	save(fig, "01_hot_day_frequency.png")


def fig_tropical_nights():
	# the mortality metric: summer nights that never cool below 20C
	tn = heat.tropical_nights(ROWS)
	decs = list(tn)
	ratio = tn[2020] / tn[1960]
	fig, ax = plt.subplots(figsize=(9, 5))
	ax.bar([f"{d}s" for d in decs], [tn[d] for d in decs],
		color="#d35400")
	ax.set_xlabel("decade")
	ax.set_ylabel("tropical nights per summer (Tmin >= 20C)")
	ax.set_title(
		"Overnight heat, Paris: the variable that tracks heat deaths\n"
		f"tropical nights/summer, ~{ratio:.0f}x the 1960s "
		"(no overnight recovery = lethal)")
	save(fig, "02_tropical_nights.png")


def main():
	print(f"loaded {len(ROWS)} days, {Y0}-{Y1}")
	fig_hot_days()
	fig_tropical_nights()
	print("done.")


if __name__ == "__main__":
	main()
