
import argparse
from typing import Iterable


def predict_temperature(x: float) -> float:
    if x < 0 or x > 100:
        print("Warning: x outside expected range (0–100)")
    return 1 * (x ** 2) - 4 * x + 5


def predict_humidity(x: float) -> float:
    return 0.5 * (x ** 2) - 2 * x + 10


def predict_pressure(x: float) -> float:
    return 1.2 * x


def run_smoke_tests(values: Iterable[float]) -> None:
    print("\nRunning smoke tests...")
    for x in values:
        t = predict_temperature(x)
        h = predict_humidity(x)
        p = predict_pressure(x)
        print(f"x={x:>6}: T={t:7.2f} °C | H={h:7.2f} % | P={p:7.2f} hPa")
    print("Smoke tests complete.\n")


def main():
    parser = argparse.ArgumentParser(description="Weather toy model (Agile Sprint 4).")
    parser.add_argument("-x", "--x", type=float, help="time step (float)")
    parser.add_argument("--run-tests", action="store_true", help="run smoke tests before computing single value")
    args = parser.parse_args()

    if args.run_tests:
        run_smoke_tests(values=[0, 1, 2, 10, -5, 120])

    if args.x is None:
        try:
            x = float(input("Enter time step (x): "))
        except ValueError:
            print("Please enter a valid number.")
            raise SystemExit(1)
    else:
        x = args.x

    temp = predict_temperature(x)
    humidity = predict_humidity(x)
    pressure = predict_pressure(x)

    print(f"Temperature: {temp:.2f} °C")
    print(f"Humidity: {humidity:.2f} %")
    print(f"Pressure: {pressure:.2f} hPa")


if __name__ == "__main__":
    main()
