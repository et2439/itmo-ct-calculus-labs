import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-darkgrid')
plt.figure(figsize=(12, 6))

def f_odd(x):
    x_mod = np.mod(x + 4*np.pi, 8*np.pi) - 4*np.pi
    out = np.zeros_like(x_mod, dtype=float)
    mask_pos = (x_mod > 0) & (x_mod < np.pi/2)
    mask_neg = (x_mod < 0) & (x_mod > -np.pi/2)
    out[mask_pos] =  np.cos(x_mod[mask_pos])
    out[mask_neg] = -np.cos(x_mod[mask_neg])
    dx = x[1] - x[0]                                                                                                  
    out[(x_mod > 0) & (x_mod < dx)] = np.nan
    out[(x_mod < 0) & (x_mod > -dx)] = np.nan
    return out

def partial_sum_s3(x, N):
    s = (1.0/(4*np.pi))*np.sin(x)
    for n in range(1, N+1):
        if n == 4:
            continue
        b_n = 2*(n - 4*np.sin(n*np.pi/8)) / (np.pi*(n**2 - 16))
        s += b_n*np.sin(n*x/4)
    return s

lbound = -12*np.pi
rbound = 12*np.pi
n_points = 6000
x = np.linspace(lbound, rbound, n_points)
N = 6000

plt.plot(x, f_odd(x), color='dodgerblue', linestyle ='--', dashes = (3, 3), linewidth = 3,  label=r'$f_2(x)$')
plt.plot(x, partial_sum_s3(x, N), color ='orangered', alpha = 0.5, linewidth = 1.5, label=f'$S_{{{N}}}(x)$')

critical_points = np.arange(-1, 2, 1)
critical_points_x = 8*np.pi*critical_points
critical_points_y = np.full_like(critical_points_x, 0, dtype=float)
plt.scatter(critical_points_x, critical_points_y, marker='o', color='crimson',
        label=r'S(x)$=0$ @ $x=8\pi * k$')

plt.axhline(0, color='slategrey', linewidth=1)
plt.axvline(0, color='slategrey', linewidth=1)
xticks_labels = [f"{i}"+r"$\pi$" for i in range (-12, 0)] + ["0"] + [f"{i}"+r"$\pi$" for i in range (1, 13)]
plt.xticks(np.linspace(lbound, rbound, len(xticks_labels)), labels=xticks_labels)
plt.title('Сумма тригонометрического ряда Фурье по синусам')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_3.png', dpi = 300)
