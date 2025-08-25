# waterfall_quadratic.py
# Simple quadratic solver used in the Waterfall model example
import math

def solve_quadratic(a, b, c):
    print(f"Solving: {a}x^2 + ({b})x + ({c})=0")
    disc = b*b - 4*a*c
    if disc > 0:
        r1 = (-b + math.sqrt(disc)) / (2*a)
        r2 = (-b - math.sqrt(disc)) / (2*a)
        print(f"Two real roots: {r1:.4f} and {r2:.4f}")
    elif disc == 0:
        r = -b / (2*a)
        print(f"One real root: {r:.4f}")
    else:
        real = -b / (2*a)
        imag = math.sqrt(-disc) / (2*a)
        print(f"Two complex roots: {real:.4f}+{imag:.4f}j and {real:.4f}-{imag:.4f}j")

if __name__ == '__main__':
    # defaults chosen to reproduce the example: 1x^2 + (-5)x + 6 -> roots 3 and 2
    a = 1
    b = -5
    c = 6
    solve_quadratic(a, b, c)
