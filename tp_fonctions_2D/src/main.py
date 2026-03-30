import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-5,5,100)
y = np.linspace(-5,5,100)
X, Y = np.meshgrid(x, y)

def f1(X,Y):
    return np.sqrt(X**2 + Y**2)

def f2(X,Y):
    return np.sin(np.sqrt(X**2 + Y**2))

def f3(X,Y):
    return (X**2 + 3*Y**2) * np.exp(-X**2 - Y**2)

def f4(X,Y):
    Z = (np.sin(X) + np.sin(Y)) / (X * Y)
    Z[np.isnan(Z)] = 0 
    return Z

Z = f4(X,Y)  # changez f1 en f2, f3, f4 pour les autres fonctions

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot_surface(X, Y, Z, cmap='viridis')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('f(X,Y)')

plt.savefig("outputs/fonction1.png")
plt.show()