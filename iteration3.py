# iteration3.py
# Third iteration: interactive prompt with option to predict again (demo)
def predict_temperature(x):
    return x**2 - 4*x + 4

def predict_humidity(x):
    return 0.5 * x**2 + 4

def predict_wind_speed(x):
    return 3.1 * x  # slightly different coefficient for variety

def run_once():
    try:
        x = float(input('Enter time (x): ').strip())
    except Exception:
        print('Invalid input, using x=2')
        x = 2.0
    print(f'Temperature: {predict_temperature(x)}')
    print(f'Humidity: {predict_humidity(x)}')
    print(f'Wind Speed: {predict_wind_speed(x)}')

if __name__ == '__main__':
    while True:
        run_once()
        again = input('Predict again? (y/n): ').strip().lower()
        if again != 'y':
            break
