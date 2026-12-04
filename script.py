import sympy as sp

t = sp.symbols('t', positive=True, real=True)

x = sp.Function('x')(t)

likning = sp.Eq(2*sp.diff(x, t, 2) + 200 * x, 0)

des = sp.dsolve(likning, x, ics={
                                x.subs(t, 0): 1.5,
                                sp.diff(x, t).subs(t, 0): 0
                            }             
)

# python script.py