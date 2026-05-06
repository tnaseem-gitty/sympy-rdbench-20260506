from sympy import Matrix

matrix = Matrix([[5, 8, 12], [0, 0, 1]])
result = matrix.T.hermite_normal_form().T
print(result)
