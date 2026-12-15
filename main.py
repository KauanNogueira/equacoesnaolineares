import numpy as np
import sympy as sp
import math

def f(x,y):
    result = x**2 + y**2 - 5
    return result

def g(x,y):
    result = x**2 - y - 2
    return result

def fd(x,y):
    result_x = 2*x
    result_y = 2*y
    return result_x, result_y

def gd(x,y):
    result_x = 2*x
    result_y = -1
    return result_x, result_y

x_0 = 2
y_0 = 2


for i in range(3):
    fdx, fdy = fd(x_0,y_0)
    gdx, gdy = gd(x_0,y_0)

    A = sp.Matrix([[fdx, fdy],[gdx, gdy]])
    b = sp.Matrix([[-f(x_0, y_0), -g(x_0, y_0)]]).transpose()
    X_k = A.cramer_solve(b) + sp.Matrix([x_0, y_0])
    x_0, y_0 = X_k

print(X_k.evalf())