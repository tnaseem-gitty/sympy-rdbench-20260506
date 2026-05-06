from tokenize import (generate_tokens, untokenize, TokenError,
    NUMBER, STRING, NAME, OP, ENDMARKER, ERRORTOKEN, NEWLINE)
from keyword import iskeyword
import ast
import unicodedata
from io import StringIO
import builtins
import types
from typing import Tuple as tTuple, Dict as tDict, Any, Callable, List, Optional, Union as tUnion

from sympy.core.basic import Basic
from sympy.core import Symbol, sympify
from sympy.core.function import Function
from sympy.utilities.misc import func_name
from sympy.functions.elementary.miscellaneous import Max, Min
from sympy.core.numbers import Float
from sympy.simplify import nsimplify

def convert_xor(tokens, local_dict, global_dict):
    """Treat XOR, ``^``, as exponentiation, ``**``."""
    result = []
    for tok in tokens:
        if tok[0] == OP and tok[1] == '^':
            result.append((OP, '**'))
        else:
            result.append(tok)
    return result

def rationalize(tokens, local_dict, global_dict):
    """Converts floats to rationals."""
    result = []
    for tok in tokens:
        if tok[0] == NUMBER:
            try:
                value = sympify(tok[1])
                if isinstance(value, Float):
                    tok = (tok[0], str(nsimplify(value)))
            except:
                pass
        result.append(tok)
    return result

standard_transformations = (
    convert_xor,
    rationalize,
    # Add other standard transformations here
)

def parse_expr(s, local_dict=None, transformations=standard_transformations, global_dict=None, evaluate=True):
    """
    Parse a string into a SymPy expression.

    Parameters:
    ===========
    s : str
        The string to parse.
    local_dict : dict, optional
        A dictionary of local variables to use when parsing.
    transformations : list, optional
        A list of transformation functions to apply to the parsed expression.
    global_dict : dict, optional
        A dictionary of global variables to use when parsing.
    evaluate : bool, optional
        If False, the returned expression will not be evaluated.

    Returns:
    ========
    A SymPy expression.

    """
    from sympy import Symbol, sympify, Eq, Ne, Lt, Le, Gt, Ge

    print(f"Parsing expression: {s}")  # Debug print

    if local_dict is None:
        local_dict = {}
    if global_dict is None:
        global_dict = {}

    # Combine local_dict and global_dict
    combined_dict = {**global_dict, **local_dict}

    # Handle relational operators
    if any(op in s for op in ['==', '!=', '<', '<=', '>', '>=']):
        lhs, op, rhs = s.partition('==')
        if op:
            return Eq(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))
        
        lhs, op, rhs = s.partition('!=')
        if op:
            return Ne(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))
        
        lhs, op, rhs = s.partition('<=')
        if op:
            return Le(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))
        
        lhs, op, rhs = s.partition('<')
        if op:
            return Lt(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))
        
        lhs, op, rhs = s.partition('>=')
        if op:
            return Ge(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))
        
        lhs, op, rhs = s.partition('>')
        if op:
            return Gt(sympify(lhs, locals=combined_dict, evaluate=evaluate),
                      sympify(rhs, locals=combined_dict, evaluate=evaluate))

    # For non-relational expressions, use sympify directly
    expr = sympify(s, locals=combined_dict, evaluate=evaluate)
    
    if not evaluate:
        return expr.doit(deep=False)
    return expr

print(f"Updated parse_expr function")  # Debug print
