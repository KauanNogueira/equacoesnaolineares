import numpy as np


def f(x,y):
    result = 0.2*(x**2) + 0.2*x*y + 0.6 
    return result

def g(x,y):
    result = 0.4*x + 0.1*x*(y**2) + 0.5
    return result

def fd(x,y):
    result_x = 0.4*x + 0.2*y
    result_y = 0.2*x
    return result_x, result_y

def gd(x,y):
    result_x = 0.4 + 0.1*(y**2)
    result_y = 0.2*x*y
    return result_x, result_y

x_0 = 0
y_0 = 0
for i in np.arange(-10, 10, 0.1):
    for j in np.arange(-10, 10, 0.01):
        x = round(i, 2)
        y = round(j, 2)
        fdx, fdy = fd(x,y)
        gdx, gdy = gd(x,y)
        if abs(fdx) + abs(fdy) < 1 and abs(gdx) + abs(gdy) < 1:
            x_0 = x
            y_0 = y
            break

print(x_0, y_0)

for i in range(100):
    x_k = f(x_0, y_0)
    y_k = g(x_0, y_0) 
    x_0 = x_k
    y_0 = y_k

print(x_0, y_0)