import random
import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt


def f(x):
    return x ** 2

a = 0  # Нижня межа
b = 2  # Верхня межа

def monte_carlo_integrate(func, a, b, num_points):
    # Визначення максимального значення функції на інтервалі для створення обмежувального прямокутника
    x_range = np.linspace(a, b, 1000)
    max_y = max(func(x_range))
    
    points_under_curve = 0
    
    for _ in range(num_points):
        # Генеруємо випадкові координати x та y в межах обмежувального прямокутника
        rand_x = random.uniform(a, b)
        rand_y = random.uniform(0, max_y)
        
        # Перевіряємо, чи точка знаходиться під кривою
        if rand_y <= func(rand_x):
            points_under_curve += 1
            
    # Площа обмежувального прямокутника
    box_area = (b - a) * max_y
    
    # Оцінка площі під кривою (значення інтеграла)
    integral_estimate = (points_under_curve / num_points) * box_area
    
    return integral_estimate

def plot_integral(func, a, b):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = func(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, 'r', linewidth=2)

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = func(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title(f'Графік інтегрування f(x) = x^2 від {a} до {b}')
    plt.grid()
    plt.show()

def main():
    # Обчислення інтеграла методом Монте-Карло
    num_points = 100000
    mc_integral_result = monte_carlo_integrate(f, a, b, num_points)

    # Обчислення інтеграла за допомогою функції quad з SciPy
    quad_result, quad_error = spi.quad(f, a, b)

    # Аналітичний розрахунок для перевірки
    # Інтеграл від x^2 є x^3/3.
    # F(b) - F(a) = (2^3 / 3) - (0^3 / 3) = 8/3
    analytical_result = (b**3 / 3) - (a**3 / 3)

    # Виведення результатів
    print("--- Результати обчислення інтеграла ---")
    print(f"Аналітичний результат: {analytical_result:.6f}")
    print(f"Результат за допомогою SciPy (quad): {quad_result:.6f} (похибка: {quad_error:.2e})")
    print(f"Результат методом Монте-Карло ({num_points} точок): {mc_integral_result:.6f}")
    
    # Побудова графіка
    plot_integral(f, a, b)


if __name__ == '__main__':
    main()
