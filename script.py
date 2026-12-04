import sympy as sp
import numpy as np
from scipy.fft import rfft, rfftfreq
from generate_data import simulate_sensor


# 1. Exact symbolic solution ( sympy )
t = sp.symbols('t', positive=True, real=True)

x = sp.Function('x')(t)

# Differential equation: 2x''(t) + 200x(t) = 0
diff_equation = sp.Eq(2*sp.diff(x, t, 2) + 200 * x, 0)

des = sp.dsolve(diff_equation, x, ics={
    x.subs(t, 0): 1.5,
    sp.diff(x, t).subs(t, 0): 0
    }             
)

print(des)

# 2. Frequency-domain diagnosis ( scipy.fft )

x_exact_fn = sp.lambdify(t, des.rhs, modules='numpy')

t_num, raw_signal, clean_signal, fs = simulate_sensor(x_exact_fn)

# Fast Fourier Transform (fft)
fft_values = rfft(raw_signal)


