import numpy as np
import matplotlib.pyplot as plt
import time

# Datos del problema 
x = np.array([50, 70, 90, 110, 130])  # Presión (kPa)
y = np.array([15, 21, 27, 33, 39])  # Caudal (L/min)

inicio = time.perf_counter()
b = (len(x) * np.sum(x*y) - np.sum(x)*np.sum(y)) / (len(x) * np.sum(x**2) - (np.sum(x))**2)
a = (np.sum(y) - b * np.sum(x)) / len(x)

# Predicción en x = 100 
x_pred = 100
y_pred = a + b * x_pred
tiempo_proc = time.perf_counter() - inicio

plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='blue', label='Datos registrados')
plt.plot(x, a + b*x, 'm--', label='Modelo lineal')
plt.scatter(x_pred, y_pred, color='red', s=100, label=f'Predicción 100 kPa ({y_pred:.2f} L/min)')
plt.title("Relación Presión-Caudal")
plt.xlabel("Presión (kPa)"); plt.ylabel("Caudal (L/min)")
plt.legend(); plt.grid(True)
plt.show()

print(f"Predicción a 100 kPa: {y_pred:.4f} L/min | Tiempo: {tiempo_proc:.6e} s")