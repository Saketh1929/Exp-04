
def predict_temperature(x: float) -> float:
    """Quadratic toy model for temperature vs. time step x."""
    return 1 * (x ** 2) - 4 * x + 5


if __name__ == "__main__":
    try:
        x = float(input("Enter time step (x): "))
    except ValueError:
        print("Please enter a valid number.")
        raise SystemExit(1)
    temp = predict_temperature(x)
    print(f"Predicted Temperature at x={x}: {temp:.2f} °C")
