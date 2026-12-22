import sympy as sym

b = sym.symbols('b', real=True, positive=True)
b_2 = sym.symbols('b_2', real=True, positive=True)
h = sym.symbols('h', real=True, positive=True)
h_2 = sym.symbols('h_2', real=True, positive=True)

b = sym.Integer(400)
b_2 = sym.Integer(300)
h = sym.Integer(500)
h_2 = sym.Integer(400)

q = sym.Integer(46000)
L = sym.Integer(5)

tau = sym.symbols('tau', real=True, positive=True)
# tau = sym.nsimplify(0.5)

A = b * h - (b - b_2) * h_2
print(f"A = {A} mm^2")

z_NC = (b * h * h / 2 - (b - b_2) * h_2 * h_2 / 2) / A
print(f"z_NC = {z_NC} mm = {z_NC.evalf()} mm")

I_zz = b * (h - h_2) **3 / 12 + b * (h - h_2) * (h - (h - h_2) / 2 - z_NC) ** 2 + b_2 * h_2 ** 3 / 12 + b_2 * h_2 * (z_NC - h_2 / 2) ** 2
print(f"I_zz = {I_zz} mm^4 = {I_zz.evalf()} mm^4")

opleg = q * L / 2
print(f"opleg = {opleg} kN")

S_z = b_2 * z_NC * z_NC / 2
print(f"S_z = {S_z} mm^3 = {S_z.evalf()} mm^3")

V = sym.symbols('V', real=True, positive=True)

eq1 = sym.Eq(tau, V * S_z / (b_2 * I_zz))
V = sym.solve(eq1, V)[0]
print(f"V = {V} kN = {V.evalf()} kN")

a = (opleg - V) / q
print(f"a = {a} m = {a.evalf()} m")