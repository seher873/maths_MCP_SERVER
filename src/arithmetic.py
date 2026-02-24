"""
Arithmetic Tools - Basic arithmetic operations.

Provides basic arithmetic calculations.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import parse_expression, format_result
from .utils.exceptions import handle_math_error, CalculationError


@mcp.tool()
@handle_math_error
def basic_arithmetic(expression: str) -> str:
    """
    Evaluate a basic arithmetic expression.
    
    Supports: +, -, *, /, **, sqrt, parentheses
    
    Args:
        expression: The arithmetic expression to evaluate.
        
    Returns:
        The result of the calculation.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    try:
        expr = parse_expression(expression)
        
        # Check for division by zero before evaluating
        try:
            result = expr.evalf()
        except ZeroDivisionError:
            return "Error: Zero se divide nahi ho sakta! Check karo expression."
        
        if result.is_infinite or result.is_nan:
            return "Error: Result undefined hai (possibly zero division)."
        
        return f"**Result**: {format_result(result)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Calculation mein kuch galat hai. Check karo: {expression}"


@mcp.tool()
@handle_math_error
def simplify_expression(expression: str) -> str:
    """
    Simplify a mathematical expression.
    
    Args:
        expression: The expression to simplify.
        
    Returns:
        Simplified form of the expression.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    try:
        expr = parse_expression(expression)
        simplified = sp.simplify(expr)
        
        if simplified == expr:
            return f"**Already Simplified**: {format_result(expr)}"
        else:
            return f"**Simplified**: {format_result(simplified)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Expression ko simplify nahi kiya ja saka."


@mcp.tool()
@handle_math_error
def evaluate_expression(expression: str, **variables: int | float) -> str:
    """
    Evaluate an expression with given variable values.
    
    Args:
        expression: The expression to evaluate.
        **variables: Variable assignments (e.g., x=2, y=3).
        
    Returns:
        The evaluated result.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    if not variables:
        return "Error: Variables ki values do. Example: x=2, y=3"
    
    try:
        expr = parse_expression(expression)
        
        # Validate variable values
        for var_name, var_value in variables.items():
            if var_value is None:
                return f"Error: Variable '{var_name}' ki value None nahi ho sakti."
            try:
                float(var_value)
            except (TypeError, ValueError):
                return f"Error: Variable '{var_name}' ki value '{var_value}' valid number nahi hai."
        
        # Substitute values
        result = expr.subs(variables)
        
        # Check for division by zero
        try:
            result_eval = result.evalf()
        except ZeroDivisionError:
            var_str = ", ".join(f"{k}={v}" for k, v in variables.items())
            return f"Error: In values ({var_str}) se zero division ho rahi hai."
        
        if result_eval.is_infinite or result_eval.is_nan:
            return "Error: Result undefined hai (possibly zero division)."
        
        var_str = ", ".join(f"{k}={v}" for k, v in variables.items())
        return f"**Result** ({var_str}): {format_result(result_eval)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Expression evaluate nahi hua. Check karo inputs."
