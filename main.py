import matplotlib.pyplot as plt
from sympy import *
from sympy.abc import x, y
import time

f = Lambda((x,y), x**2 + y**2 - 5)
g = Lambda((x,y), x**2 - y - 2)

f_dx = Lambda((x,y), Derivative(f.args[1], x, evaluate=True))
f_dy = Lambda((x,y), Derivative(f.args[1], y, evaluate=True))
g_dx = Lambda((x,y), Derivative(g.args[1], x, evaluate=True))
g_dy = Lambda((x,y), Derivative(g.args[1], y, evaluate=True))

x_0 = 2
y_0 = 2

start = time.perf_counter()
for i in range(20):
    A = Matrix([[f_dx(x_0, y_0), f_dy(x_0, y_0)],[g_dx(x_0, y_0), g_dy(x_0, y_0)]])
    b = Matrix([[-f(x_0, y_0), -g(x_0, y_0)]]).transpose()
    X_k = A.cramer_solve(b) + Matrix([x_0, y_0])
    x_0, y_0 = X_k
    end = time.perf_counter()
    print(X_k.evalf(), i, f"Time elapsed: {end - start:.4f}")

print(X_k.evalf())