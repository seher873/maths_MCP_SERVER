"""
Algebra Tools - Linear equations, quadratic equations, simplification, factorization.

Provides algebraic problem solving capabilities.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import parse_expression, parse_equation, format_result, get_variable
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


@mcp.tool()
@handle_math_error
def solve_linear(equation: str, var: str | None = None) -> str:
    """
    Solve a linear equation.
    
    Args:
        equation: The linear equation (must contain '=').
        var: Optional variable name (default: 'x').
        
    Returns:
        Solution of the equation.
    """
    if not equation or not equation.strip():
        return "Error: Equation khali nahi ho sakta."
    
    try:
        eq = parse_equation(equation)
        variable = get_variable(eq, var)
        
        # Check if it's actually linear
        lhs = eq.lhs - eq.rhs
        if lhs.is_polynomial(variable):
            poly = sp.Poly(lhs, variable)
            degree = poly.degree()
            
            if degree == 0:
                return "Error: Yeh constant equation hai, koi variable nahi hai."
            if degree > 1:
                return f"Error: Yeh linear equation nahi hai (degree = {degree}). Quadratic equation ke liye solve_quadratic use karo."
        
        solution = sp.solve(eq, variable)
        
        if not solution:
            return "Error: Is equation ka koi solution nahi hai."
        
        # Check for complex solutions
        if any(sol.is_complex and not sol.is_real for sol in solution):
            return "Error: Solution complex number hai, real solution nahi hai."
        
        sol = solution[0]
        return f"**Solution**: {variable} = {format_result(sol)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Equation solve nahi hui. Check karo syntax."


@mcp.tool()
@handle_math_error
def solve_quadratic(equation: str, var: str | None = None) -> str:
    """
    Solve a quadratic equation.
    
    Args:
        equation: The quadratic equation (must contain '=').
        var: Optional variable name (default: 'x').
        
    Returns:
        Solutions of the quadratic equation.
    """
    if not equation or not equation.strip():
        return "Error: Equation khali nahi ho sakta."
    
    try:
        eq = parse_equation(equation)
        variable = get_variable(eq, var)
        
        # Rearrange to standard form
        lhs = eq.lhs - eq.rhs
        lhs = sp.expand(lhs)
        
        if lhs.is_polynomial(variable):
            poly = sp.Poly(lhs, variable)
            degree = poly.degree()
            
            if degree == 0:
                return "Error: Yeh constant equation hai, koi variable nahi hai."
            if degree == 1:
                return f"Error: Yeh linear equation hai (degree = 1). solve_linear use karo."
            if degree > 2:
                return f"Error: Yeh quadratic equation nahi hai (degree = {degree}). Highest power 2 honi chahiye."
        
        solutions = sp.solve(eq, variable)
        
        if not solutions:
            return "Error: Is equation ka koi solution nahi hai."
        
        # Filter real solutions
        real_solutions = [sol for sol in solutions if sol.is_real]
        
        if not real_solutions:
            # Show complex solutions with message
            if len(solutions) == 1:
                return f"**Complex Solution**: {variable} = {format_result(solutions[0])} (complex number)"
            else:
                sol_str = ", ".join(f"{variable} = {format_result(sol)}" for sol in solutions)
                return f"**Complex Solutions**: {sol_str} (complex numbers)"
        
        if len(real_solutions) == 1:
            return f"**Solution**: {variable} = {format_result(real_solutions[0])}"
        else:
            sol_str = ", ".join(f"{variable} = {format_result(sol)}" for sol in real_solutions)
            return f"**Solutions**: {sol_str}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Quadratic equation solve nahi hui. Check karo syntax."


@mcp.tool()
@handle_math_error
def simplify_or_factor(expression: str) -> str:
    """
    Simplify or factorize an algebraic expression.
    
    Automatically determines whether to simplify or factor based on the expression.
    
    Args:
        expression: The algebraic expression.
        
    Returns:
        Simplified or factored form of the expression.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    try:
        expr = parse_expression(expression)
        
        # Try factorization first for polynomials
        if expr.is_polynomial():
            try:
                factored = sp.factor(expr)
                if factored != expr:
                    return f"**Factored Form**: {format_result(factored)}"
            except Exception:
                pass  # Fall through to simplify
        
        # Otherwise simplify
        try:
            simplified = sp.simplify(expr)
            if simplified != expr:
                return f"**Simplified**: {format_result(simplified)}"
            else:
                return f"**Already Simplified**: {format_result(expr)}"
        except Exception:
            return f"**Expression**: {format_result(expr)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Expression ko simplify/factor nahi kiya ja saka."


@mcp.tool()
@handle_math_error
def factorize(expression: str) -> str:
    """
    Factorize an algebraic expression.
    
    Args:
        expression: The algebraic expression to factorize.
        
    Returns:
        Factored form of the expression.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    try:
        expr = parse_expression(expression)
        
        if not expr.is_polynomial():
            return "Error: Sirf polynomials ko factorize kiya ja sakta hai."
        
        factored = sp.factor(expr)
        
        if factored == expr:
            # Check if it's already a product
            if expr.is_Mul:
                return f"**Already Factored**: {format_result(expr)}"
            return f"**Prime/Already Factored**: {format_result(expr)}"
        else:
            return f"**Factored Form**: {format_result(factored)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Expression ko factorize nahi kiya ja saka."


@mcp.tool()
@handle_math_error
def expand_expression(expression: str) -> str:
    """
    Expand an algebraic expression.
    
    Args:
        expression: The expression to expand.
        
    Returns:
        Expanded form of the expression.
    """
    if not expression or not expression.strip():
        return "Error: Expression khali nahi ho sakta."
    
    try:
        expr = parse_expression(expression)
        expanded = sp.expand(expr)
        
        if expanded == expr:
            return f"**Already Expanded**: {format_result(expr)}"
        else:
            return f"**Expanded Form**: {format_result(expanded)}"
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Expression ko expand nahi kiya ja saka."
