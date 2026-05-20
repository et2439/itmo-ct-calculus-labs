import numpy as np
import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8-darkgrid')
plt.figure(figsize=(12, 6))

def f_even(x):
    y = np.mod(x + 4*np.pi, 8*np.pi) - 4*np.pi
    a = np.abs(y)
    return np.where(a < np.pi/2, np.cos(a), 0.0)

def partial_sum_s2(x, N):
    s = np.full_like(x, 1.0/(4*np.pi))             
    s += (1.0/8.0)*np.cos(x)                          
    for n in range(1, N+1):
        if n == 4:
            continue
        a_n = 8*np.cos(n*np.pi/8) / (np.pi*(16 - n**2))
        s += a_n*np.cos(n*x/4)
    return s

lbound = -12*np.pi
rbound = 12*np.pi
n_points = 1000
x = np.linspace(lbound, rbound, n_points)
N = 1000

plt.plot(x, f_even(x), color='dodgerblue', linestyle ='--', dashes = (3, 3), linewidth = 3,  label=r'$f_1(x)$')
plt.plot(x, partial_sum_s2(x, N), color ='orangered', alpha = 0.5, linewidth = 1.5, label=f'$S_{{{N}}}(x)$')

plt.axhline(0, color='slategrey', linewidth=1)
plt.axvline(0, color='slategrey', linewidth=1)
xticks_labels = [f"{i}"+r"$\pi$" for i in range (-12, 0)] + ["0"] + [f"{i}"+r"$\pi$" for i in range (1, 13)]
plt.xticks(np.linspace(lbound, rbound, len(xticks_labels)), labels=xticks_labels)
plt.title('Сумма тригонометрического ряда Фурье по косинусам')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.tight_layout()
plt.savefig('figures/figure_2.png', dpi = 300)
