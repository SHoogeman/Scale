import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
import os 
a = -3.79435112675148e-05
b = -19.448113373468736

path = os.getcwd() 
data_path = path + fr"\Scale\Data\18-5-2026\datalog.txt"
data_date = os.path.basename(os.path.dirname(data_path))
plots_dir = os.path.join(path, "Scale", "plots")
os.makedirs(plots_dir, exist_ok=True)

def save_plot(fig, filename):
    fig.savefig(os.path.join(plots_dir, f"{data_date}_{filename}"), bbox_inches="tight")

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

data = np.loadtxt(data_path, delimiter=',', skiprows=117, max_rows=1440, dtype=str) #indexed because some rows are not data, but tests. 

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
AH_input = AH(Temp_input, relative_humidity_input)
AH_output = AH(Temp_output, relative_humidity_output)

dm = weight[1:] - weight[:-1]

T_graph = np.linspace(0, len(Time), len(Time))


plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 9,
    "axes.labelsize": 10,
    "axes.linewidth": 0.8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "savefig.dpi": 300,
})

def plot_variable(variable, label, unit, smooth_size=15, times=None):
    """Plot weight together with a measured variable on a twin y-axis."""
    if times is None:
        times = Time

    fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True)
    line1 = ax1.plot(times, weight - weight[0], label="Weight", color="blue")
    ax1.tick_params(axis="x", labelrotation=45)
    ax1.set_xticks(Time[::100])
    ax1.set_xlabel("$t$ (minutes)")
    ax1.set_ylabel("$m$ (kg)")
    ax1.minorticks_on()
    ax1.spines["top"].set_visible(False)
    ax1.set_ylim(bottom=0)
    ax1.set_xlim(left=0, right=len(Time))

    ax2 = ax1.twinx()
    ax2.spines = ax1.spines
    filtered = uniform_filter1d(variable, size=smooth_size, mode="nearest")
    line2 = ax2.plot(times, filtered, label=label, color="orange")
    ax2.set_ylabel(f"{label} ({unit})")

    lines = line1 + line2
    labels = [line.get_label() for line in lines]
    ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)
    filename = label.lower().replace(" ", "_").replace("%", "percent") + ".png"
    save_plot(fig, filename)



plot_variable(AH_input, "Absolute Humidity Input", r"kg m$^{-3}$")
plot_variable(AH_output, "Absolute Humidity Output", r"kg m$^{-3}$")
plot_variable(amp, "Current", "A", smooth_size=10)
plot_variable(Pressure_input, "Pressure Input", "Pa")
plot_variable(Pressure_output, "Pressure Output", "Pa")
plot_variable(Temp_input, "Temperature Input", "°C")
plot_variable(Temp_output, "Temperature Output", "°C")
plot_variable(relative_humidity_input, "Relative Humidity Input", "%")
plot_variable(relative_humidity_output, "Relative Humidity Output", "%")
#plot_variable(dm, "Change in Weight", "kg", smooth_size=15, times=Time[1:])

