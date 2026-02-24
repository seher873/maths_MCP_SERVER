"""
Helper utilities for MyMCPMaths.

Common functions for parsing, formatting, and error handling.
"""

import sympy as sp

from .exceptions import ParseError, ValidationError, CalculationError


def parse_expression(expr_str: str) -> sp.Expr:
    """
    Parse a string expression into a sympy expression.
    
    Args:
        expr_str: The mathematical expression as a string.
        
    Returns:
        Parsed sympy expression.
        
    Raises:
        ParseError: If the expression cannot be parsed.
    """
    if not expr_str or not expr_str.strip():
        raise ParseError("Expression khali nahi ho sakta.")
    
    expr_str = expr_str.strip()
    
    try:
        return sp.sympify(expr_str)
    except sp.SympifyError:
        raise ParseError(f"'{expr_str}' ko parse nahi kiya ja saka. Check karo syntax (e.g., 2*x + 3).")
    except Exception:
        raise ParseError(f"'{expr_str}' samajh nahi aaya. Sahi syntax mein likho.")


def parse_equation(equation_str: str) -> sp.Eq:
    """
    Parse a string equation into a sympy equation.
    
    Args:
        equation_str: The equation as a string (must contain '=').
        
    Returns:
        Parsed sympy equation.
        
    Raises:
        ParseError: If the equation is invalid or missing '='.
    """
    if not equation_str or not equation_str.strip():
        raise ParseError("Equation khali nahi ho sakta.")
    
    equation_str = equation_str.strip()
    
    if "=" not in equation_str:
        raise ParseError("Equation mein '=' sign zaroori hai. Example: 2x + 3 = 7")
    
    try:
        lhs_str, rhs_str = equation_str.split("=", 1)
        lhs_str = lhs_str.strip()
        rhs_str = rhs_str.strip()
        
        if not lhs_str or not rhs_str:
            raise ParseError("Equation ke dono sides empty nahi ho sakte. Example: 2x + 3 = 7")
        
        lhs = sp.sympify(lhs_str)
        rhs = sp.sympify(rhs_str)
        return sp.Eq(lhs, rhs)
    except sp.SympifyError:
        raise ParseError(f"Equation '{equation_str}' ko parse nahi kiya ja saka. Check karo syntax.")
    except Exception:
        raise ParseError(f"Equation '{equation_str}' samajh nahi aayi. Sahi format mein likho.")


def format_result(result: sp.Expr | sp.Number | float | int | str | list | dict) -> str:
    """
    Format a result for display.
    
    Args:
        result: The result to format.
        
    Returns:
        Formatted string representation.
    """
    try:
        if isinstance(result, (sp.Expr, sp.Number)):
            return str(result)
        elif isinstance(result, float):
            if result == int(result):
                return str(int(result))
            return f"{result:.6f}".rstrip('0').rstrip('.')
        elif isinstance(result, (list, tuple)):
            return ", ".join(format_result(item) for item in result)
        elif isinstance(result, dict):
            return ", ".join(f"{k}={format_result(v)}" for k, v in result.items())
        else:
            return str(result)
    except Exception:
        return str(result)


def safe_float(value: sp.Expr | sp.Number | float | int) -> float:
    """
    Safely convert a sympy expression or number to float.
    
    Args:
        value: The value to convert.
        
    Returns:
        Float representation.
        
    Raises:
        CalculationError: If conversion fails.
    """
    try:
        if isinstance(value, (sp.Expr, sp.Number)):
            return float(value.evalf())
        return float(value)
    except (TypeError, ValueError):
        raise CalculationError(f"Value '{value}' ko number mein convert nahi kiya ja saka.")


def get_variable(equation: sp.Eq, var_name: str | None = None) -> sp.Symbol:
    """
    Extract or create the variable symbol from an equation.
    
    Args:
        equation: The sympy equation.
        var_name: Optional variable name (default: 'x').
        
    Returns:
        The variable symbol.
    """
    if var_name:
        return sp.Symbol(var_name)
    
    symbols = equation.free_symbols
    if symbols:
        for sym in symbols:
            if sym.name == 'x':
                return sym
        return list(symbols)[0]
    
    return sp.Symbol('x')


def validate_number(value: int | float | str, name: str = "Value") -> int | float:
    """
    Validate and convert a value to number.
    
    Args:
        value: The value to validate.
        name: Name of the value for error message.
        
    Returns:
        Numeric value.
        
    Raises:
        ValidationError: If value cannot be converted to number.
    """
    if value is None:
        raise ValidationError(f"{name} required hai.")
    
    try:
        if isinstance(value, str):
            value = value.strip()
            if value.lower() == 'x':
                raise ValidationError(f"{name} numeric hona chahiye, 'x' nahi.")
            if '.' in value:
                return float(value)
            return int(value)
        return value
    except (ValueError, TypeError):
        raise ValidationError(f"{name} valid number nahi hai: '{value}'")


def validate_positive_integer(value: int, name: str = "Value") -> int:
    """
    Validate that a value is a positive integer.
    
    Args:
        value: The value to validate.
        name: Name of the value for error message.
        
    Returns:
        The validated integer.
        
    Raises:
        ValidationError: If value is not a positive integer.
    """
    if value is None:
        raise ValidationError(f"{name} required hai.")
    
    try:
        int_val = int(value)
        if int_val <= 0:
            raise ValidationError(f"{name} positive hona chahiye (got {int_val}).")
        return int_val
    except (ValueError, TypeError):
        raise ValidationError(f"{name} valid integer nahi hai: '{value}'")


def validate_matrix(matrix: list, name: str = "Matrix") -> tuple[int, int]:
    """
    Validate a matrix structure and return dimensions.
    
    Args:
        matrix: 2D list representing the matrix.
        name: Name of the matrix for error message.
        
    Returns:
        Tuple of (rows, cols).
        
    Raises:
        ValidationError: If matrix is invalid.
    """
    if matrix is None:
        raise ValidationError(f"{name} required hai.")
    
    if not isinstance(matrix, list):
        raise ValidationError(f"{name} list honi chahiye.")
    
    if not matrix:
        raise ValidationError(f"{name} empty nahi ho sakta.")
    
    if not all(isinstance(row, list) for row in matrix):
        raise ValidationError(f"{name} ki har row list honi chahiye.")
    
    if not matrix[0]:
        raise ValidationError(f"{name} ki pehli row empty nahi ho sakta.")
    
    cols = len(matrix[0])
    rows = len(matrix)
    
    for i, row in enumerate(matrix):
        if len(row) != cols:
            raise ValidationError(f"{name} Row {i+1} mein {len(row)} elements hain, expected {cols}. Sab rows equal length ki honi chahiye.")
    
    return (rows, cols)
