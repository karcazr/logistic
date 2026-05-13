import numpy as np
import matplotlib.pyplot as plt

r = 0.5
K = 100
P = 5

dt = 0.1
steps = 200

values = []

for i in range(steps):
    dP = r * P * (1 - P/K)
    P = P + dP * dt
    values.append(P)

plt.plot(values)
plt.title("Logistic Growth Simulation")
plt.show()