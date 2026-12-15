from sympy import Lambda, Derivative, lambdify
from sympy.abc import x, y
import numpy as np
import time

_f = Lambda((x,y), x**2 + y**2 - 5)
_g = Lambda((x,y), x**2 - y - 2)
_f_dx = Lambda((x,y), Derivative(_f.args[1], x, evaluate=True))
_f_dy = Lambda((x,y), Derivative(_f.args[1], y, evaluate=True))
_g_dx = Lambda((x,y), Derivative(_g.args[1], x, evaluate=True))
_g_dy = Lambda((x,y), Derivative(_g.args[1], y, evaluate=True))

f = lambdify(_f.variables, _f.expr, "numpy")
g = lambdify(_g.variables, _g.expr, "numpy")
f_dx = lambdify(_f_dx.variables, _f_dx.expr, "numpy")
f_dy = lambdify(_f_dy.variables, _f_dy.expr, "numpy")
g_dx = lambdify(_g_dx.variables, _g_dx.expr, "numpy")
g_dy = lambdify(_g_dy.variables, _g_dy.expr, "numpy")

x_0 = 2
y_0 = 2

err = 0.00001

start = time.perf_counter()
while True:
    A = np.array([[f_dx(x_0, y_0), f_dy(x_0, y_0)],[g_dx(x_0, y_0), g_dy(x_0, y_0)]])
    b = np.array([[-f(x_0, y_0), -g(x_0, y_0)]]).T
    X_k = np.linalg.solve(A, b) + np.array([x_0, y_0])

    if abs(X_k[0][0] - x_0)/X_k[0][0] < err and abs(X_k[1][1] - y_0)/X_k[1][1] < err:
        break

    x_0, y_0 = X_k[0][0] , X_k[1][1]

end = time.perf_counter()

print(f"The answer vector is: {X_k[0].T}, it took {end - start:.4f} seconds")

