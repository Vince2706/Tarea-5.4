import numpy as np
import matplotlib.pyplot as plt
import time

# Datos del problema [cite: 560]
x = np.array([0, 2, 4, 6, 8])  # Posición (cm)
y = np.array([100, 92, 85, 78, 71])  # Temperatura (°C)

inicio = time.perf_counter()
b = (len(x) * np.sum(x*y) - np.sum(x)*np.sum(y)) / (len(x) * np.sum(x**2) - (np.sum(x))**2)
a = (np.sum(y) - b * np.sum(x)) / len(x)

# Estimación en x = 5 [cite: 563]
x_est = 5
y_est = a + b * x_est
tiempo_proc = time.perf_counter() - inicio

plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='green', label='Datos térmicos')
plt.plot(x, a + b*x, 'r-', label='Línea de tendencia')
plt.plot(x_est, y_est, 'ks', label=f'Estimación en x=5 ({y_est:.2f}°C)')
plt.title("Descenso de Temperatura en la Barra")
plt.xlabel("Posición (cm)"); plt.ylabel("Temperatura (°C)")
plt.legend(); plt.grid(True)
plt.show()

print(f"Estimación en x=5: {y_est:.4f} °C | Tiempo: {tiempo_proc:.6e} s")