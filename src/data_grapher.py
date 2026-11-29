
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data.csv")

df["Motor_State"] = df["Motor_State"].map({
    "OFF": 0,
    "ON": 1
})

df["Motor_Speed"] = pd.to_numeric(df["Motor_Speed"], errors="coerce")

df = df.dropna(subset=["Temperature_C", "Motor_State", "Motor_Speed"])

# Mapping our off and on values to be 0 and 1 respectively

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 9))

ax1.scatter(
    df["Temperature_C"],
    df["Motor_State"],
    alpha=0.5,
    s=20
)

# Making our scatterplots

ax1.set_yticks([0, 1], ["OFF", "ON"])
# Showing ON vs OFF on the graph based on the binary value

ax1.set_xlabel("Temperature (°C)")
ax1.set_ylabel("Motor State")
ax1.set_title("DC Fan Motor State vs Temperature")
ax1.axvline(x=30, linestyle="--", label="Threshold")
# Showing our fan on temperature threshold

ax1.grid(True)
ax1.legend()

speed_data = df.groupby("Temperature_C", as_index=False)["Motor_Speed"].mean()
speed_data = speed_data.sort_values("Temperature_C")

ax2.plot(
    speed_data["Temperature_C"],
    speed_data["Motor_Speed"],
    marker="o",
    linewidth=2,
    label="Recorded Motor Speed"
)

# Plotting recorded motor speed as a line graph

temp_range = np.linspace(
    df["Temperature_C"].min(),
    df["Temperature_C"].max(),
    300
)

expected_speed = np.where(
    temp_range <= 30,
    0,
    np.clip(100 + (temp_range - 30) * 15.5, 100, 255)
)

ax2.plot(
    temp_range,
    expected_speed,
    linestyle="--",
    linewidth=2,
    label="Expected PWM Response"
)

ax2.set_xlabel("Temperature (°C)")
ax2.set_ylabel("Motor Speed (PWM)")
ax2.set_title("Temperature vs Motor Speed")
ax2.set_ylim(-5, 270)
ax2.axvline(x=30, linestyle=":", label="Threshold")
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()
