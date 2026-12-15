import sympy as sym

b = sym.Integer(440)
b_2 = sym.Integer(200)
h = sym.Integer(370)
h_2 = sym.Integer(250)

q = sym.symbols('q', real=True, positive=True)
L = sym.symbols('L', real=True, positive=True)

A = b * h - (b - b_2) * h_2
print(f"A = {A} mm^2")

z_NC = (b * h * h / 2 - (b - b_2) * h_2 * h_2 / 2) / A
print(f"z_NC = {z_NC} mm = {z_NC.evalf()} mm")

opleg = q * L / 2
print(f"opleg = {opleg} kN")

