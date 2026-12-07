import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
import os 
from datetime import datetime, timedelta
a = -3.79435112675148e-05
b = -19.448113373468736

path = os.getcwd() 
data_path = path + fr"\Scale\Data\4-5-2026\datalog.txt"
data_date = os.path.basename(os.path.dirname(data_path))
plots_dir = os.path.join(path, "Scale", "plots")
os.makedirs(plots_dir, exist_ok=True)


def format_times_with_start_date(times, start_date):
   
    current_date = datetime.strptime(start_date, "%d-%m-%Y").date()
    previous_time = None
    formatted = []

    for t_str in times:
        parsed_time = datetime.strptime(t_str.strip(), "%H:%M").time()

        # Advance by one day if time wraps past midnight
        if previous_time is not None and parsed_time < previous_time:
            current_date += timedelta(days=1)

        combined = datetime.combine(current_date, parsed_time)
        formatted.append(combined.strftime("%d-%m-%Y %H:%M"))
        previous_time = parsed_time

    return formatted



def save_plot(fig, filename):
    fig.savefig(os.path.join(plots_dir, f"{data_date}_{filename}"), bbox_inches="tight", dpi=300)

def linear(x):
    return a*x + b



def e_s(T: float) -> float:
    """The function calculates the saturation vapor pressure of water at a given temperature T in Celsius."""
    e = 6.112 * np.exp((17.67 * T) / (T + 243.5))
    return e

def AH(T: float, RH: float) -> float:
    """The function calculates the absolute humidity in g/m3 given the temperature T in Celsius and relative humidity RH in percentage."""
    AH = (216.7 * (RH / 100) * e_s(T)) / (T + 273.15)
    return AH

data = np.loadtxt(data_path, delimiter=',', skiprows=140, max_rows=1440, dtype=str) #indexed because some rows are not data, but tests. 

Time = data[:, 0]
Pressure_output = data[:, 1].astype(float)
Temp_output = data[:, 2].astype(float)
relative_humidity_output = data[:, 3].astype(float)
Pressure_input = data[:, 4].astype(float)
Temp_input = data[:, 5].astype(float)
relative_humidity_input = data[:, 6].astype(float)
raw_weight = data[:, 7].astype(float)
weight = linear(raw_weight)
amp = data[:, 8].astype(float)

mass = weight - weight[0]
dm = mass[1:] - mass[:-1]

T_graph = np.linspace(0, len(Time), len(Time))


Time_formatted = format_times_with_start_date(Time, data_date)
print(f"Time_formatted: {Time_formatted[-1]}")  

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

fig, ax1 = plt.subplots(figsize=(10, 4), constrained_layout=True)  # plot of the mass
averaged = uniform_filter1d(dm, size=15, mode="nearest")
line1 = ax1.plot(Time_formatted[1:], averaged, label=r"$\Delta m$", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time_formatted[1::100])
ax1.set_xlabel("$t$ (min)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_off()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)
ax1.set_xlim(right=len(Time_formatted))


ax2 = ax1.twinx()
ax2.spines = ax1.spines
line2 = ax2.plot(Time_formatted[1:],
    uniform_filter1d(AH(Temp_input, relative_humidity_input) - AH(Temp_output, relative_humidity_output), size=15, mode="nearest")[1:],
    label=r"$AH_{\text{input}} - AH_{\text{output}}$",
    color="orange",
)
ax2.set_xlim(left=0, right=len(Time_formatted))
ax2.set_xlabel(r"$t$ (minutes)")
ax2.set_ylabel(r"$AH_{\text{input}} - AH_{\text{output}}\;(\mathrm{g\,m^{-3}})$")


lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.5, fontsize=13, markerscale=1)


save_plot(fig, "1 dm_absolute_humditiy_differnce_input_minus_output_averaged_15.png")


fig, ax1 = plt.subplots(figsize=(10, 4), constrained_layout=True)  # plot of the mass
line1 = ax1.plot(Time_formatted, uniform_filter1d(Temp_input, size=15, mode="nearest"), label=r"$T_{\text{input}}$", color="red")
line3 = ax1.plot(Time_formatted, uniform_filter1d(Temp_output, size=15, mode="nearest"), label=r"$T_{\text{output}}$", color="maroon")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time_formatted[1::100])
ax1.set_xlabel("$t$ (min)")
ax1.set_ylabel(r"$T$ (°C)")
ax1.minorticks_off()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0, top=np.max([np.max(Temp_input), np.max(Temp_output)]) + 5)
ax1.set_xlim(left=0, right=len(Time_formatted))


ax2 = ax1.twinx()
ax2.spines = ax1.spines
ax2.set_ylim(bottom=0, top=np.max(amp) + 0.7)
line2 = ax2.plot(
    Time_formatted,
    uniform_filter1d(amp, size=15, mode="nearest"),
    label=r"$I$",
    color="green",
)
ax2.set_xlabel(r"$t$ (minutes)")
ax2.set_ylabel(r"$I\;(\mathrm{A})$")


lines = line1 + line3 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.5, fontsize=13, markerscale=1, ncol=3)


save_plot(fig, "2 temperature_input_output_averaged_15.png")


fig, ax1 = plt.subplots(figsize=(10, 4), constrained_layout=True)  # plot of the mass
line1 = ax1.plot(Time_formatted[1:], uniform_filter1d(dm, size=15, mode="nearest"), label=r"$\Delta m$", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time_formatted[1::100])
ax1.set_xlabel("$t$ (min)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_off()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)
ax1.set_xlim(left=0, right=len(Time_formatted))


ax2 = ax1.twinx()
ax2.spines = ax1.spines
ax2.set_ylim(bottom=0, top=np.max(amp) + 0.5)
line2 = ax2.plot(
    Time_formatted[1:],
    uniform_filter1d(amp[1:], size=15, mode="nearest"),
    label=r"$I$",
    color="green",
)
ax2.set_xlabel(r"$t$ (minutes)")
ax2.set_ylabel(r"$I\;(\mathrm{A})$")


lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.5, fontsize=13, markerscale=1, ncol=2)


save_plot(fig, "3 dm_vs_I.png")


fig, ax1 = plt.subplots(figsize=(10, 4), constrained_layout=True)  # plot of the mass
line1 = ax1.plot(Time_formatted, uniform_filter1d(mass, size=15, mode="nearest"), label=r"$m$", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time_formatted[1::100])
ax1.set_xlabel("$t$ (min)")
ax1.set_ylabel(r"$m$ (kg)")
ax1.minorticks_off()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0, top=np.max(mass) + 5)
ax1.set_xlim(left=0, right=len(Time_formatted))


ax2 = ax1.twinx()
ax2.spines = ax1.spines
line2 = ax2.plot(
    Time_formatted,
    uniform_filter1d(AH(Temp_output, relative_humidity_output), size=15, mode="nearest"),
    label=r"$AH_{\text{output}}$",
    color="orange",
)
ax2.set_ylim(bottom=4, top=9)
ax2.set_xlabel(r"$t$ (min)")
ax2.set_ylabel(r"$AH_{\text{output}}\;(\mathrm{g/m^3})$")


lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.5, fontsize=13, markerscale=1, ncol=2)


save_plot(fig, "4 m_vs_AH_output.png")
plt.show()