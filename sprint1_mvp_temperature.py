# sprint1_mvp_temperature.py - Sprint 1 MVP
def predict_temperature(x):
    return 1 * x**2 - 4 * x + 5

if __name__ == '__main__':
    try:
        x = float(input('Enter time step (x): '))
    except Exception:
        x = 0.0
    temp = predict_temperature(x)
    print(f'Predicted Temperature at x={x:.1f} is {temp:.2f}°C')
