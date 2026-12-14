import numpy as np
import math

def f(x,y):
    result = 0.7*math.sin(x) + 0.2*math.cos(x)
    return result

def g(x,y):
    result = 0.7*math.cos(x) - 0.2*math.sin(x)
    return result

def fd(x,y):
    result_x = 0.7*math.cos(x)
    result_y = -0.2*math.sin(x)
    return result_x, result_y

def gd(x,y):
    result_x = -0.7*math.sin(x)
    result_y = -0.2*math.cos(x)
    return result_x, result_y

start = -10
end = 10
step = 0.01
err = 0.0002


stop = False
x_0 = 0
y_0 = 0
for i in np.arange(start, end, step):
    for j in np.arange(start, end, step):
        x = round(i, 3)
        y = round(j, 3)
        fdx, fdy = fd(x,y)
        gdx, gdy = gd(x,y)
        if abs(fdx) + abs(fdy) < 1 and abs(gdx) + abs(gdy) < 1:
            x_0 = x
            y_0 = y
            stop = True
            break
    if stop:
        break

print(x_0, y_0)

for i in range(100):
    x_k = f(x_0, y_0)
    y_k = g(x_0, y_0) 
    if abs(x_k - x_0)/x_k < err and abs(y_k - y_0)/y_k < err:
        x_0 = x_k
        y_0 = y_k
        print(i)
        break
    x_0 = x_k
    y_0 = y_k

    

print(x_0, y_0)