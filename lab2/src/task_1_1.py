import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-darkgrid')
plt.figure(figsize=(12, 6))

def f_periodic(x):
    x_mod = np.mod(x, 4*np.pi)
    out = np.where(x_mod < np.pi/2, np.cos(x_mod), 0.0)
    out = out.copy().astype(float)
    dx = x[1] - x[0]                                                                                                  
    out[x_mod < dx] = np.nan
    return out

def partial_sum_s1(x, N):
    s = np.full_like(x, 1.0/(4*np.pi))
    s += (1.0/8.0)*np.cos(x) + (1.0/(4*np.pi))*np.sin(x)
    for n in range(1, N+1):
        if n == 2:
            continue
        a_n = 2*np.cos(n*np.pi/4) / (np.pi*(4 - n**2))
        b_n = (n - 2*np.sin(n*np.pi/4)) / (np.pi*(n**2 - 4))
        s += a_n*np.cos(n*x/2) + b_n*np.sin(n*x/2)
    return s
lbound = -4*np.pi
rbound = 4*np.pi
n_points = 1000
x = np.linspace(lbound, rbound, n_points)
N = 1000

plt.plot(x, f_periodic(x), color='dodgerblue', linestyle ='--', dashes = (3, 2), linewidth = 3,  label=r'$f^*(x)$')
plt.plot(x, partial_sum_s1(x, N), color ='orangered', alpha = 0.5, linewidth = 1.5, label=f'$S_{{{N}}}(x)$')

critical_points = np.arange(-1, 2, 1)
critical_points_x = 4*np.pi*critical_points
critical_points_y = np.full_like(critical_points_x, 0.5, dtype=float)
plt.scatter(critical_points_x, critical_points_y, marker='o', color='crimson',
        label=r'S(x)$=1/2$ @ $x=4\pi * k$')

plt.axhline(0, color='slategrey', linewidth=1)
plt.axvline(0, color='slategrey', linewidth=1)
xticks_labels = [f"{i}"+r"$\pi$/2" for i in range (-8, 0)] + ["0"] + [f"{i}"+r"$\pi$/2" for i in range (1, 9)]
plt.xticks(np.linspace(lbound, rbound, len(xticks_labels)), labels=xticks_labels)
plt.title('Сумма тригонометрического ряда Фурье')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_1.png', dpi = 300)
