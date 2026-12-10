import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.optimize import curve_fit
import os 
import pandas as pd


a = -4.0512523274988005e-05
b = -16.40137635957496

path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(path, "LOG00142.txt")

data = np.genfromtxt(data_path, delimiter=',', skip_header=2, dtype=object, filling_values="0", autostrip=True, loose=True, invalid_raise=False)

Time = data[:, 0]
i = np.arange(len(Time))
Count = data[:, 1].astype(float)

raw_timestamps = Time

s = pd.Series(raw_timestamps).str.decode('utf-8')

dt = pd.to_datetime(s, format='%d-%m-%Y %H:%M:%S')

result = pd.DataFrame({'date': dt.dt.day, 'hour': dt.dt.hour}).to_numpy()
day = result[:, 0]
hour = result[:, 1]

day_start = 27
day_end = 29
hour_start_end = 17
i_day_start = np.where((day == day_start) & (hour >= hour_start_end))[0][0]
i_day_end = np.where((day == day_end) & (hour < hour_start_end))[0][-1]



def linear(x, a, b):
    return a*x + b

Mass = linear(Count, a, b)

Mass_weekend = Mass[i_day_start:i_day_end]
dm = Mass_weekend[1:] - Mass_weekend[:-1]
print(np.std(dm))
print(np.mean(dm))
Time_weekend = Time[i_day_start:i_day_end]
Time_weekend_without_seconds = [t[:-3] for t in Time_weekend]
print(f"time_weekend_without_seconds: {Time_weekend_without_seconds[0]}")
mean_mass_weekend = np.mean(Mass_weekend)
uncertainty_weekend = np.std(Mass_weekend)
#mean_mass = np.mean(Mass)
#std_mass = np.std(Mass)



Names = np.array(["Zero", "Sjoerd", "Liam", "Koen", "Richard", "Tim", "Sam", "Joaquin", "Dorian", "Emma", "Elio", "Danielle"])
Mass = np.array([0, 109.95, 91.05, 86.7, 95.15, 104.40, 104.05, 74.55, 74.55, 64.80, 58.65, 64.40])
Count = np.array([-520334.40, -3446526.00, -2907385.25, -2791163.50, -3006724.24, -3259088.00, -3248268.50, -2474684.25, -2472603.75, -2223376.25, -2058640.75, -2205856.25])

result = np.array([-3432588.00])
result_mass = np.array([110.60])

Mass_x = np.linspace(min(Mass), max(Mass), 100)

def linear(x, a, b):
    return a*x + b

pop, cov = curve_fit(linear, Count, Mass)

perr = np.sqrt(np.diag(cov))

print("a =", pop[0], "±", perr[0])
print("b =", pop[1], "±", perr[1])

fit_counts = np.linspace(Count.min(), Count.max(), 200)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 13,
    "axes.labelsize": 13,
    "axes.linewidth": 0.8,
    "xtick.labelsize": 13,
    "ytick.labelsize": 13,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "savefig.dpi": 300,
})

dt_weekend = dt.iloc[i_day_start:i_day_end]
mass_deviation = Mass_weekend - mean_mass_weekend


fig, (ax, ax2) = plt.subplots(1, 2, figsize=(20, 4), constrained_layout=True)
ax.plot(Time_weekend_without_seconds, mass_deviation, "o", markersize=5, markerfacecolor="none", color="blue", label=fr"$\sigma$ = {uncertainty_weekend:.4f} kg, $m_{{offset}}$ = {mean_mass_weekend:.4f} kg")
ax.set_xlim(0, len(Time_weekend)+10)
ax.set_ylim(-0.05, 0.11)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.set_xlabel("$t$ (min)")
ax.set_ylabel("$m$ (kg)")
ax.tick_params(axis='x', rotation=45)
ax.set_xticks(Time_weekend_without_seconds[::300])
ax.legend(frameon=False, loc='upper right')

ax2.plot(fit_counts, linear(fit_counts, *pop), color="blue", linewidth=1.6,
        label="Linear fit", zorder=2)
colors = plt.cm.tab20(np.linspace(0, 1, len(Names)))
for name, count, mass, color in zip(Names, Count, Mass, colors):
    ax2.errorbar(count, mass, yerr=5, xerr=0.1, fmt="o", linestyle="none",
        markersize=4.5, markerfacecolor="white", markeredgecolor=color,
        markeredgewidth=1.2, ecolor=color, elinewidth=0.8, capsize=2,
        zorder=3)
ax2.set_xlabel("$N$")
ax2.set_ylabel("$m$ (kg)")
ax2.tick_params(which="both", top=False, right=False)
ax2.minorticks_off()
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
fit_handle = Line2D([], [], color="blue", linewidth=1.6, label="y = ax + b")
name_handles = [Line2D([], [], marker="o", linestyle="none", markersize=4.5,
              markerfacecolor="white", markeredgecolor=color,
              markeredgewidth=1.2, label=name)
          for name, color in zip(Names, colors)]
fit_legend = ax2.legend(handles=[fit_handle], frameon=False,
                      loc="upper right",
                      handlelength=1.2)
ax2.add_artist(fit_legend)
ax2.legend(handles=name_handles, title="Calibration points",
         frameon=False, loc="upper left", bbox_to_anchor=(1.02, 1),
         handlelength=1.2, borderaxespad=0.0)
plt.savefig(os.path.join(path, "uncertainty_plot_with_calibration.png"), dpi=300, bbox_inches="tight")
plt.show()
