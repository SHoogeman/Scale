import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
import os 
a = -3.79435112675148e-05
b = -19.448113373468736

path = os.getcwd() 
data_path = path + fr"\Scale\Data\4-5-2026\datalog.txt"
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

fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True) # plot of the mass 

line1 = ax1.plot(Time[1:], dm, label="Difference in Mass", color='blue')
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)  # Set the lower limit of the y-axis to 0
ax1.set_xlim(left=0, right=len(Time))  # Set the lower limit of the x-axis to 0


ax2 = ax1.twinx()  # create a second y-axis
ax2.spines = ax1.spines
absolute_humidity_difference = AH(Temp_output, relative_humidity_output) - AH(Temp_input, relative_humidity_input)
line2 = ax2.plot(Time, uniform_filter1d(absolute_humidity_difference, size=15, mode="nearest"), label="Absolute Humidity Difference (Output - Input)", color='orange')
ax2.set_xlabel("$t$ (minutes)")
ax2.set_ylabel(r"$AH_{\text{output}} - AH_{\text{input}}\;(\mathrm{g\,m^{-3}})$")


lines = line1 + line2 
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)

save_plot(fig, "weight_absolute_humidity_difference.png")
plt.show()



fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True) # plot of the mass 

line1 = ax1.plot(Time[1:], dm, label="Difference in Mass", color='blue')
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)  # Set the lower limit of the y-axis to 0
ax1.set_xlim(left=0, right=len(Time))  # Set the lower limit of the x-axis to 0


ax2 = ax1.twinx()  # create a second y-axis
ax2.spines = ax1.spines
absolute_humidity_difference = AH(Temp_output, relative_humidity_output) - AH(Temp_input, relative_humidity_input)
line2 = ax2.plot(Time, uniform_filter1d(absolute_humidity_difference, size=15, mode="nearest"), label="Absolute Humidity Difference (Output - Input)", color='orange')
ax2.set_xlabel("$t$ (minutes)")
ax2.set_ylabel(r"$AH_{\text{output}} - AH_{\text{input}}\;(\mathrm{g\,m^{-3}})$")


lines = line1 + line2 
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)



save_plot(fig, "weight_absolute_humidity_difference_2.png")
plt.show()



fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True) # plot of the mass 

line1 = ax1.plot(Time[1:], dm, label="Difference in Mass", color='blue')
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)  # Set the lower limit of the y-axis to 0
ax1.set_xlim(left=0, right=len(Time))  # Set the lower limit of the x-axis to 0


ax2 = ax1.twinx()  # create a second y-axis
ax2.spines = ax1.spines
line2 = ax2.plot(Time, uniform_filter1d(amp, size=10, mode="nearest"), label="Current", color='orange')
ax2.set_xlabel("$t$ (minutes)")
ax2.set_ylabel(r"$I\;(\mathrm{A})$")


lines = line1 + line2 
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)



save_plot(fig, "weight_current.png")
plt.show()


def plot_variable(variable=None, label="Mass", unit="kg", smooth_size=15, times=None):
    """Plot the mass change, optionally alongside a measured variable."""

    fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True)
    mass_times = Time[1:]
    filtered = uniform_filter1d(dm, size=smooth_size, mode="nearest")
    line1 = ax1.plot(mass_times, filtered, label="Difference in Mass", color="blue")
    ax1.tick_params(axis="x", labelrotation=45)
    ax1.set_xticks(Time[1::100])
    ax1.set_xlabel("$t$ (minutes)")
    ax1.set_ylabel(r"$\Delta m$ (kg)")
    ax1.minorticks_on()
    ax1.spines["top"].set_visible(False)
    ax1.set_ylim(bottom=0)
    ax1.set_xlim(left=0, right=len(Time))

    lines = line1
    if variable is not None:
        variable = np.asarray(variable)
        if times is None:
            if len(variable) == len(Time):
                times = Time
            elif len(variable) == len(mass_times):
                times = mass_times
            else:
                raise ValueError("Variable length must match Time or the mass-change series.")
        elif len(times) != len(variable):
            raise ValueError("times and variable must have the same length.")

        ax2 = ax1.twinx()
        ax2.spines = ax1.spines
        line2 = ax2.plot(times, variable, label=label, color="orange")
        ax2.set_ylabel(f"{label} ({unit})")
        lines += line2

    labels = [line.get_label() for line in lines]
    ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)
    filename = label.lower().replace(" ", "_").replace("%", "percent") + ".png"
    save_plot(fig, filename)



# plot_variable(Pressure_input, "P_{\\text{input}}", "Pa")
# plot_variable(Pressure_output, "P_{\\text{output}}", "Pa")
# plot_variable(Temp_input, "T_{\\text{input}}", "°C")
# plot_variable(Temp_output, "T_{\\text{output}}", "°C")
# plot_variable(relative_humidity_input, "\\phi_{\\text{input}}", "%")
# plot_variable(relative_humidity_output, "\\phi_{\\text{output}}", "%")



fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True) # plot of the mass 
averaged = uniform_filter1d(dm, size=15, mode="nearest")
line1 = ax1.plot(Time[1:], averaged, label="Difference in Mass", color='blue')
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)  # Set the lower limit of the y-axis to 0
ax1.set_xlim(left=0, right=len(Time))  # Set the lower limit of the x-axis to 0


ax2 = ax1.twinx()  # create a second y-axis
ax2.spines = ax1.spines
line2 = ax2.plot(Time, uniform_filter1d(Temp_input, size=15, mode="nearest"), label="Temperature (Input)", color='orange')
ax2.set_xlabel("$t$ (minutes)")
ax2.set_ylabel(r"$T_{\text{input}}\;(\mathrm{°C})$")


lines = line1 + line2 
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)



save_plot(fig, "dm_averaged_temp_in.png")
plt.show()


fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True)  # plot of the mass
averaged = uniform_filter1d(dm, size=15, mode="nearest")
line1 = ax1.plot(Time[1:], averaged, label="Difference in Mass", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)
ax1.set_xlim(left=0, right=len(Time))


ax2 = ax1.twinx()
ax2.spines = ax1.spines
line2 = ax2.plot(
    Time,
    uniform_filter1d(AH(Temp_output, relative_humidity_output) - AH(Temp_input, relative_humidity_input), size=15, mode="nearest"),
    label="Absolute Humidity Difference (Output - Input)",
    color="orange",
)
ax2.set_xlabel("$t$ (minutes)")
ax2.set_ylabel(r"$AH_{\text{output}} - AH_{\text{input}}\;(\mathrm{g\,m^{-3}})$")


lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)


save_plot(fig, "dm_averaged_absolute_humidity_difference.png")
plt.show()


fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True)
averaged_dm = uniform_filter1d(dm, size=15, mode="nearest")
line1 = ax1.plot(Time[1:], averaged_dm, label="Difference in Mass", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)
ax1.set_xlim(left=0, right=len(Time))

absolute_humidity_difference = AH(Temp_output, relative_humidity_output) - AH(Temp_input, relative_humidity_input)
line2 = ax1.twinx().plot(
    Time,
    uniform_filter1d(absolute_humidity_difference, size=15, mode="nearest"),
    label="Absolute Humidity Difference (Output - Input)",
    color="orange",
)
ax2 = plt.gca()
ax2.set_ylabel(r"$AH_{\text{output}} - AH_{\text{input}}\;(\mathrm{g\,m^{-3}})$")

lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)
save_plot(fig, "dm_averaged_absolute_humidity_difference.png")
plt.show()


fig, ax1 = plt.subplots(figsize=(15, 5), constrained_layout=True)
mass = uniform_filter1d(weight, size=15, mode="nearest")
line1 = ax1.plot(Time, mass, label="Difference in Mass", color="blue")
ax1.tick_params(axis="x", labelrotation=45)
ax1.set_xticks(Time[1::100])
ax1.set_xlabel("$t$ (minutes)")
ax1.set_ylabel(r"$\Delta m$ (kg)")
ax1.minorticks_on()
ax1.spines["top"].set_visible(False)
ax1.set_ylim(bottom=0)
ax1.set_xlim(left=0, right=len(Time))

absolute_humidity_difference = AH(Temp_output, relative_humidity_output) - AH(Temp_input, relative_humidity_input)
ax2 = ax1.twinx()
line2 = ax2.plot(
    Time,
    uniform_filter1d(absolute_humidity_difference, size=15, mode="nearest"),
    label="Absolute Humidity Difference (Output - Input)",
    color="orange",
)
ax2.set_ylabel(r"$AH_{\text{output}} - AH_{\text{input}}\;(\mathrm{g\,m^{-3}})$")

lines = line1 + line2
labels = [line.get_label() for line in lines]
ax1.legend(lines, labels, frameon=False, loc="upper right", handlelength=1.8)
save_plot(fig, "dm_averaged_absolute_humidity_difference_output_minus_input.png")
plt.show()