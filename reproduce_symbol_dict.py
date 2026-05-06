import sympy
import inspect

def print_class_info(cls):
    print(f"Class: {cls.__name__}")
    print(f"  __slots__: {getattr(cls, '__slots__', None)}")
    print(f"  has __dict__: {'__dict__' in dir(cls)}")

s = sympy.Symbol('s')

print("Symbol instance:")
print(f"  has __dict__: {'__dict__' in dir(s)}")
if '__dict__' in dir(s):
    print(f"  __dict__ content: {s.__dict__}")

print("\nClass hierarchy:")
for cls in inspect.getmro(type(s)):
    print_class_info(cls)

print("\nScript completed successfully, no errors.")
