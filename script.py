import sympy as sp
import numpy as np
from scipy.fft import rfft, rfftfreq
from generate_data import simulate_sensor

t = sp.symbols('t', positive=True, real=True)

x = sp.Function('x')(t)

likning = sp.Eq(2*sp.diff(x, t, 2) + 200 * x, 0)

des = sp.dsolve(likning, x, ics={
    x.subs(t, 0): 1.5,
    sp.diff(x, t).subs(t, 0): 0
    }             
)

print(des)

x_exact_fn = sp.lambdify(t, des.rhs, modules='numpy')


# python script.py