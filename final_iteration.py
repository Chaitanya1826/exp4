# final_iteration.py
# Final iterative model: polished interactive loop with units & formatted output
def predict_temperature(x):
    # Slightly different coefficients for the 'final' solver
    return 0.5 * x**2 - x

def predict_humidity(x):
    return 1.0 * x + 4.0

def predict_wind_speed(x):
    return 3.0 * x

if __name__ == '__main__':
    while True:
        s = input('Enter time (x): ').strip()
        try:
            x = float(s)
        except Exception:
            print('Invalid input, please enter a number.')
            continue
        print(f'Temperature: {predict_temperature(x):.2f}°C')
        print(f'Humidity: {predict_humidity(x):.2f}%')
        print(f'Wind Speed: {predict_wind_speed(x):.2f} km/h')
        again = input('Predict again? (y/n): ').strip().lower()
        if again != 'y':
            break
