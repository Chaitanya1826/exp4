# iteration2.py
# Second iteration: add humidity and wind-speed predictions
def predict_temperature(x):
    return x**2 - 4*x + 4

def predict_humidity(x):
    # small quadratic to show growth with x
    return 0.5 * x**2 + 4

def predict_wind_speed(x):
    # linear behaviour for demo purposes
    return 3.9 * x

if __name__ == '__main__':
    x = 2  # demo run (matches the example logs)
    print(f'Weather Prediction at x={x}')
    print(f'Temperature: {predict_temperature(x)}')
    print(f'Humidity: {predict_humidity(x)}')
    print(f'Wind Speed: {predict_wind_speed(x)}')
