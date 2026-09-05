def numerical_derivatives(f, x, h=1e-7):
    return (f(x+h)-f(x))/(2*h)

def f(x):
    return x**2

for x in [-2, -1, 0, 1, 2]:
    numerical = numerical_derivatives(f, x)
    analytical = 2 * x
    print(f"x={x:2d}  f'(x) numerical={numerical:.6f}  analytical={analytical:.1f}")

