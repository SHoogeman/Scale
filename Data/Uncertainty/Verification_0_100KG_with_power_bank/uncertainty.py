import numpy as np
import matplotlib.pyplot as plt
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


fig, ax = plt.subplots(figsize=(10, 4), constrained_layout=True)
ax.plot(Time_weekend, mass_deviation, "o", markersize=5, markerfacecolor="none", color="blue", label=fr"$\sigma$ = {uncertainty_weekend:.4f} kg, $m_{{offset}}$ = {mean_mass_weekend:.4f} kg")
ax.set_xlim(0, len(Time_weekend)+10)
ax.set_ylim(-0.05, 0.11)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.set_xlabel("$t$ (sec)")
ax.set_ylabel("$m$ (kg)")
ax.tick_params(axis='x', rotation=45)
ax.set_xticks(Time_weekend[::300])
ax.legend(frameon=False, loc='upper right')
fig.canvas.draw()
print(ax.get_position().bounds)
#plt.savefig(os.path.join(path, "uncertainty_0_100KG_power_bank_with_seconds.png"), dpi=600, bbox_inches="tight")
plt.show()
