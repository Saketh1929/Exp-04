
import matplotlib.pyplot as plt


def predict_temperature(x: float) -> float:
    return 1 * (x ** 2) - 4 * x + 5


def predict_humidity(x: float) -> float:
    return 0.5 * (x ** 2) - 2 * x + 10


def predict_pressure(x: float) -> float:
    return 1.2 * x


def plot_series(x_values, y_values, title, y_label):
    plt.figure()
    plt.plot(x_values, y_values, label=title)
    plt.title(title)
    plt.xlabel("Time step (x)")
    plt.ylabel(y_label)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()


if __name__ == "__main__":
    x_values = list(range(0, 11))  # 0..10 inclusive
    temps = [predict_temperature(x) for x in x_values]
    hums = [predict_humidity(x) for x in x_values]
    press = [predict_pressure(x) for x in x_values]

    plot_series(x_values, temps, "Temperature (°C) vs Time", "Temperature (°C)")
    plot_series(x_values, hums, "Humidity (%) vs Time", "Humidity (%)")
    plot_series(x_values, press, "Pressure (hPa) vs Time", "Pressure (hPa)")

    plt.show()
