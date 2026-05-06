from sympy import Symbol

m = Symbol('m', even=True)
print("m.is_finite:", m.is_finite)
print("m.is_even:", m.is_even)

n = Symbol('n', even=True, finite=False)
print("n.is_finite:", n.is_finite)
print("n.is_even:", n.is_even)

# Add a check for finiteness implication
if m.is_even and m.is_finite is True:
    print("Issue resolved: m is even and finite")
else:
    print("Issue not resolved: m is even but not necessarily finite")

if n.is_even and n.is_finite is False:
    print("Explicit setting preserved: n is even but not finite")
else:
    print("Explicit setting not preserved: n should be even but not finite")

print("Script completed successfully, no errors.")
