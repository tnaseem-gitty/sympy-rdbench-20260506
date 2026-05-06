from sympy import IndexedBase, pycode
p = IndexedBase("p")

result = pycode(p[0])
print(f"Result of pycode(p[0]): {result}")

print("Script completed successfully, no errors.")
