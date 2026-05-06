import sympy
from sympy.printing.mathml import mathml

x2, x, y, z = sympy.symbols('x2 x y z')
y1 = x2*z + x2**3
y2 = x*z + x**3

f = open('sympy_test.html', 'w')
f.write('<html><body>\n')
f.write('<h2>Expression with x2:</h2>\n')
f.write(sympy.mathml(y1, printer='presentation') + '\n')
f.write('<h2>Expression with x:</h2>\n')
f.write(sympy.mathml(y2, printer='presentation') + '\n')
f.write('</body></html>\n')
f.close()

print("MathML content written to sympy_test.html")
print("Script completed successfully, no errors.")
