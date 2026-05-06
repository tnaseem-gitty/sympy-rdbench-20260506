from sympy.codegen.ast import String

# Create an instance of String
s = String('foo')

# Check argument invariance
assert s.func(*s.args) == s, "Argument invariance failed"

print("Test passed: Argument invariance holds for String class.")
