"""
Trigonometry Tools - Trigonometric values and identities.

Provides trigonometric calculations.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import format_result
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


@mcp.tool()
@handle_math_error
def trig_value(function: str, angle: str | float | int) -> str:
    """
    Calculate trigonometric function value for an angle.
    
    Supports: sin, cos, tan, cot, sec, cosec
    
    Args:
        function: The trigonometric function (sin, cos, tan, cot, sec, cosec).
        angle: The angle in degrees or as a sympy expression (e.g., 30, "pi/4").
        
    Returns:
        The trigonometric value.
    """
    if not function or not function.strip():
        return "Error: Trigonometric function name required hai."
    
    if angle is None:
        return "Error: Angle value required hai."
    
    try:
        func_name = function.lower().strip()
        
        # Map function names
        func_map = {
            'sin': sp.sin,
            'cos': sp.cos,
            'tan': sp.tan,
            'cot': sp.cot,
            'sec': sp.sec,
            'cosec': sp.csc,
            'csc': sp.csc,
        }
        
        if func_name not in func_map:
            valid_funcs = ", ".join(func_map.keys())
            return f"Error: '{function}' valid trig function nahi hai. Use: {valid_funcs}"
        
        trig_func = func_map[func_name]
        
        # Parse angle
        angle_val = None
        angle_display = str(angle)
        
        if isinstance(angle, str):
            angle_str = angle.lower().strip()
            
            if 'degree' in angle_str or '°' in angle_str:
                # Extract numeric value and convert to radians
                num_str = angle_str.replace('degree', '').replace('°', '').strip()
                try:
                    num_val = float(num_str)
                    angle_val = sp.rad(num_val)
                    angle_display = f"{num_val}°"
                except ValueError:
                    return f"Error: Angle '{angle}' ko parse nahi kiya ja saka."
            elif 'pi' in angle_str:
                # Already in radians (sympy format)
                try:
                    angle_val = sp.sympify(angle_str)
                    angle_display = angle_str
                except Exception:
                    return f"Error: Angle '{angle}' ko parse nahi kiya ja saka."
            else:
                # Assume degrees if it's a plain number
                try:
                    num_val = float(angle_str)
                    angle_val = sp.rad(num_val)
                    angle_display = f"{num_val}°"
                except ValueError:
                    return f"Error: Angle '{angle}' ko parse nahi kiya ja saka."
        else:
            # Numeric angle - assume degrees
            try:
                angle_val = sp.rad(float(angle))
                angle_display = f"{angle}°"
            except (TypeError, ValueError):
                return f"Error: Angle '{angle}' valid number nahi hai."
        
        if angle_val is None:
            return f"Error: Angle '{angle}' ko parse nahi kiya ja saka."
        
        # Calculate
        result = trig_func(angle_val)
        
        # Try to get exact value
        try:
            exact_result = sp.simplify(result)
        except Exception:
            exact_result = result
        
        # Get numeric approximation
        try:
            numeric_result = exact_result.evalf()
        except (ValueError, TypeError):
            return f"Error: Result calculate nahi hua."
        
        # Check for undefined values (tan 90°, etc.)
        if numeric_result.is_infinite or (isinstance(numeric_result, float) and abs(numeric_result) > 1e10):
            return f"Error: **{function}({angle_display})** undefined hai (90° ke odd multiples pe)."
        
        if exact_result.is_number and exact_result.is_real:
            if exact_result != numeric_result:
                return f"**{function}({angle_display})** = {format_result(exact_result)} ≈ {format_result(numeric_result)}"
            else:
                return f"**{function}({angle_display})** = {format_result(exact_result)}"
        else:
            return f"**{function}({angle_display})** = {format_result(numeric_result)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Trig calculation mein kuch galat hai. Check karo inputs."


@mcp.tool()
@handle_math_error
def trig_identity(identity: str) -> str:
    """
    Verify or explain a trigonometric identity.
    
    Args:
        identity: The identity to verify (e.g., "sin^2(x) + cos^2(x) = 1").
        
    Returns:
        Verification result or explanation.
    """
    if not identity or not identity.strip():
        return "Error: Identity string khali nahi ho sakta."
    
    try:
        identity_lower = identity.lower().strip()
        
        # Common identities
        identities = {
            "sin^2(x) + cos^2(x) = 1": "✓ **Pythagorean Identity**: sin²(x) + cos²(x) = 1 (Always true)",
            "1 + tan^2(x) = sec^2(x)": "✓ **Identity**: 1 + tan²(x) = sec²(x)",
            "1 + cot^2(x) = csc^2(x)": "✓ **Identity**: 1 + cot²(x) = csc²(x)",
            "sin(2x) = 2sin(x)cos(x)": "✓ **Double Angle**: sin(2x) = 2sin(x)cos(x)",
            "cos(2x) = cos^2(x) - sin^2(x)": "✓ **Double Angle**: cos(2x) = cos²(x) - sin²(x)",
            "sin(a + b) = sin(a)cos(b) + cos(a)sin(b)": "✓ **Sum Formula**: sin(A+B) = sin(A)cos(B) + sin(A)sin(B)",
            "cos(a + b) = cos(a)cos(b) - sin(a)sin(b)": "✓ **Sum Formula**: cos(A+B) = cos(A)cos(B) - sin(A)sin(B)",
        }
        
        # Check for known identities
        for key, value in identities.items():
            if key.lower() in identity_lower or identity_lower in key.lower():
                return value
        
        # Try to verify using sympy
        if "=" in identity:
            try:
                lhs_str, rhs_str = identity.split("=", 1)
                x = sp.Symbol('x')
                lhs = sp.sympify(lhs_str.strip(), locals={'x': x, 'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan})
                rhs = sp.sympify(rhs_str.strip(), locals={'x': x, 'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan})
                
                # Simplify both sides
                diff = sp.simplify(lhs - rhs)
                if diff == 0:
                    return f"✓ **Verified**: {identity} is a valid identity."
                else:
                    return f"✗ **Not an Identity**: {identity} is not always true."
            except Exception:
                pass
        
        return f"Identity '{identity}' ke liye specific result available nahi hai. Standard form mein try karo."
    except Exception:
        return f"Error: Identity verify nahi hui. Check karo syntax."
