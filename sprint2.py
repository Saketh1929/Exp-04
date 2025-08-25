
def predict_temperature(x: float) -> float:
    return 1 * (x ** 2) - 4 * x + 5


def predict_humidity(x: float) -> float:
    return 0.5 * (x ** 2) - 2 * x + 10


def predict_pressure(x: float) -> float:
    # Simple linear toy model; in real systems add baseline pressure.
    return 1.2 * x


if __name__ == "__main__":
    try:
        x = float(input("Enter time step (x): "))
    except ValueError:
        print("Please enter a valid number.")
        raise SystemExit(1)

    print(f"Temperature: {predict_temperature(x):.2f} °C")
    print(f"Humidity: {predict_humidity(x):.2f} %")
    print(f"Pressure: {predict_pressure(x):.2f} hPa")
