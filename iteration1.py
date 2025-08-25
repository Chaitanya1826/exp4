# iteration1.py
# First iteration: very small MVP - temperature predictor (simple polynomial)
def predict_temperature(x):
    # simple quadratic chosen to produce zero at x=2 (demo)
    return x**2 - 4*x + 4

if __name__ == '__main__':
    try:
        s = input('Enter time (x) [press Enter to use default 2]: ').strip()
        x = float(s) if s != '' else 2.0
    except Exception:
        x = 2.0
    temp = predict_temperature(x)
    # Print as integer when it's integral to match example logs
    if float(temp).is_integer():
        temp = int(temp)
    print(f'Predicted temperature at x={int(x)} is {temp}')
