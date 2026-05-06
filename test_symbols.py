from sympy import symbols, Function

def test_nested_tuple_symbols():
    q, u = symbols(('q:2', 'u:2'), cls=Function)
    print("Type of q[0]:", type(q[0]))
    print("Type of u[0]:", type(u[0]))
    print("q:", q)
    print("u:", u)

if __name__ == "__main__":
    test_nested_tuple_symbols()
