"""
Proportion Tools - Ratio and proportion calculations.

Solves proportion problems.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import format_result, validate_number
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


@mcp.tool()
@handle_math_error
def proportion_solve(a: int | float | str | None = None,
                     b: int | float | str | None = None,
                     c: int | float | str | None = None,
                     d: int | float | str | None = None,
                     proportion: str | None = None) -> str:
    """
    Solve a proportion problem.
    
    Solves a:b = c:d (or a/b = c/d) where one value is unknown (use 'x' or variable).
    
    Args:
        a, b, c, d: The four values of proportion (one can be 'x' for unknown).
        proportion: Alternative string format like "3:4 = x:12" or "3/4 = x/12".
        
    Returns:
        The value of the unknown.
    """
    try:
        # Handle string proportion format
        if proportion:
            return _parse_proportion_string(proportion)
        
        # Handle numeric format
        if a is None and b is None and c is None and d is None:
            return "Error: Proportion values do. Example: a=3, b=4, c=6, d='x'"
        
        values = [a, b, c, d]
        value_names = ['a', 'b', 'c', 'd']
        
        # Find unknown and parse values
        unknown_idx = None
        numeric_values = []
        
        for i, val in enumerate(values):
            if val is None:
                if unknown_idx is not None:
                    return "Error: Sirf ONE value unknown ho sakta hai. Abhi 2+ values missing hain."
                unknown_idx = i
                numeric_values.append(sp.Symbol('x'))
            elif isinstance(val, str):
                val_lower = val.lower().strip()
                if val_lower == 'x':
                    if unknown_idx is not None:
                        return "Error: Sirf ONE value unknown ho sakta hai."
                    unknown_idx = i
                    numeric_values.append(sp.Symbol('x'))
                else:
                    try:
                        numeric_values.append(sp.sympify(val))
                    except Exception:
                        return f"Error: Value '{val}' ko parse nahi kiya ja saka."
            else:
                try:
                    numeric_values.append(sp.sympify(val))
                except Exception:
                    return f"Error: Value '{val}' ko parse nahi kiya ja saka."
        
        a_val, b_val, c_val, d_val = numeric_values
        
        # Check for zero denominators
        if b_val == 0 or d_val == 0:
            return "Error: Denominator (b ya d) zero nahi ho sakta."
        
        if unknown_idx is None:
            # All values known - verify proportion
            ratio1 = a_val / b_val
            ratio2 = c_val / d_val
            
            if sp.simplify(ratio1 - ratio2) == 0:
                return f"✓ **Proportion Valid Hai**: {a}:{b} = {c}:{d}"
            else:
                return f"✗ **Proportion Valid Nahi Hai**: {a}/{b} = {format_result(ratio1)}, {c}/{d} = {format_result(ratio2)}"
        
        # Solve for unknown
        # a/b = c/d => a*d = b*c
        equation = sp.Eq(a_val * d_val, b_val * c_val)
        x = sp.Symbol('x')
        solution = sp.solve(equation, x)
        
        if not solution:
            return "Error: Solution nahi mila."
        
        unknown_name = value_names[unknown_idx]
        result = solution[0]
        
        return f"**Solution**: {unknown_name} = {format_result(result)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Proportion solve nahi hui. Check karo inputs."


def _parse_proportion_string(proportion: str) -> str:
    """Parse a string proportion like '3:4 = x:12' or '3/4 = x/12'."""
    try:
        if not proportion or not proportion.strip():
            return "Error: Proportion string khali nahi ho sakta."
        
        prop = proportion.replace(' ', '').lower()
        
        # Try to split by '='
        if '=' not in prop:
            return "Error: Proportion mein '=' sign zaroori hai. Example: 3:4 = x:12"
        
        parts = prop.split('=')
        if len(parts) != 2:
            return "Error: Invalid proportion format. Ek hi '=' hona chahiye. Use 'a:b = c:d' ya 'a/b = c/d'."
        
        left = parts[0]
        right = parts[1]
        
        if not left or not right:
            return "Error: '=' ke dono sides empty nahi ho sakte."
        
        # Parse left side
        if ':' in left:
            left_parts = left.split(':')
        elif '/' in left:
            left_parts = left.split('/')
        else:
            return "Error: Left side mein ':' ya '/' ratio separator hona chahiye."
        
        # Parse right side
        if ':' in right:
            right_parts = right.split(':')
        elif '/' in right:
            right_parts = right.split('/')
        else:
            return "Error: Right side mein ':' ya '/' ratio separator hona chahiye."
        
        if len(left_parts) != 2:
            return "Error: Left ratio mein exactly 2 values hone chahiye."
        if len(right_parts) != 2:
            return "Error: Right ratio mein exactly 2 values hone chahiye."
        
        a, b = left_parts[0], left_parts[1]
        c, d = right_parts[0], right_parts[1]
        
        # Convert to numeric/symbol
        def parse_val(v, name):
            if v == 'x':
                return sp.Symbol('x')
            try:
                val = sp.sympify(v)
                if val == 0 and name in ['b', 'd']:
                    raise ValidationError(f"{name} zero nahi ho sakta (denominator).")
                return val
            except Exception:
                raise ValidationError(f"Value '{v}' parse nahi hui.")
        
        try:
            a_val = parse_val(a, 'a')
            b_val = parse_val(b, 'b')
            c_val = parse_val(c, 'c')
            d_val = parse_val(d, 'd')
        except ValidationError as e:
            return str(e)
        
        # Find unknown
        values = [a_val, b_val, c_val, d_val]
        value_names = ['a', 'b', 'c', 'd']
        
        unknown_idx = None
        for i, val in enumerate(values):
            if val == sp.Symbol('x'):
                if unknown_idx is not None:
                    return "Error: Sirf ONE value unknown ('x') ho sakta hai."
                unknown_idx = i
        
        if unknown_idx is None:
            # Verify
            if b_val == 0 or d_val == 0:
                return "Error: Denominator zero nahi ho sakta."
            if sp.simplify(a_val/b_val - c_val/d_val) == 0:
                return f"✓ **Proportion Valid Hai**: {proportion}"
            else:
                return f"✗ **Proportion Valid Nahi Hai**."
        
        # Solve
        equation = sp.Eq(a_val * d_val, b_val * c_val)
        x = sp.Symbol('x')
        solution = sp.solve(equation, x)
        
        if solution:
            return f"**Solution**: {value_names[unknown_idx]} = {format_result(solution[0])}"
        else:
            return "Error: Solution nahi mila."
    except ValidationError as e:
        return str(e)
    except Exception:
        return f"Error: Proportion parse nahi hui. Use format: '3:4 = x:12' ya '3/4 = x/12'."


@mcp.tool()
@handle_math_error
def ratio_simplify(a: int | float, b: int | float) -> str:
    """
    Simplify a ratio a:b to its simplest form.
    
    Args:
        a: First quantity.
        b: Second quantity.
        
    Returns:
        Simplified ratio.
    """
    try:
        if a is None or b is None:
            return "Error: Dono values (a aur b) required hain."
        
        # Parse values
        try:
            if isinstance(a, str):
                a = float(a) if '.' in str(a) else int(a)
            if isinstance(b, str):
                b = float(b) if '.' in str(b) else int(b)
        except (ValueError, TypeError):
            return f"Error: Values '{a}' aur '{b}' valid numbers nahi hain."
        
        if b == 0:
            return "Error: Ratio ka denominator (b) zero nahi ho sakta."
        
        # Handle negative values
        if a < 0 and b < 0:
            a, b = -a, -b
        elif b < 0:
            a, b = -a, -b
        
        # Convert to integers if possible
        if isinstance(a, float) or isinstance(b, float):
            # Find a common multiplier
            multiplier = 1
            while multiplier < 1000000:  # Safety limit
                a_mult = a * multiplier
                b_mult = b * multiplier
                if a_mult == int(a_mult) and b_mult == int(b_mult):
                    a = int(a_mult)
                    b = int(b_mult)
                    break
                multiplier *= 10
            else:
                return f"Error: Decimal values ko integer ratio mein convert nahi kiya ja saka."
        else:
            a = int(abs(a))
            b = int(abs(b))
        
        # Find GCD
        gcd = sp.gcd(a, b)
        
        a_simplified = a // gcd
        b_simplified = b // gcd
        
        if a_simplified == b_simplified:
            return f"**Simplified Ratio**: {a}:{b} = 1:1"
        else:
            return f"**Simplified Ratio**: {a}:{b} = {a_simplified}:{b_simplified}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Ratio simplify nahi hua."
