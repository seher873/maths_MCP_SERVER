"""
Geometry Tools - Distance, midpoint, and geometric calculations.

Provides geometric calculations for coordinate geometry.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import format_result, validate_number
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


def _validate_coordinate(value: int | float, name: str) -> int | float:
    """Validate a coordinate value."""
    if value is None:
        raise ValidationError(f"{name} coordinate required hai.")
    try:
        return float(value) if isinstance(value, str) else value
    except (ValueError, TypeError):
        raise ValidationError(f"{name} coordinate '{value}' valid number nahi hai.")


@mcp.tool()
@handle_math_error
def distance_points(x1: int | float, y1: int | float,
                    x2: int | float, y2: int | float) -> str:
    """
    Calculate the distance between two points.
    
    Uses the distance formula: d = √[(x₂-x₁)² + (y₂-y₁)²]
    
    Args:
        x1, y1: Coordinates of the first point.
        x2, y2: Coordinates of the second point.
        
    Returns:
        The distance between the two points.
    """
    try:
        # Validate coordinates
        x1 = _validate_coordinate(x1, "x1")
        y1 = _validate_coordinate(y1, "y1")
        x2 = _validate_coordinate(x2, "x2")
        y2 = _validate_coordinate(y2, "y2")
        
        # Calculate distance
        dx = x2 - x1
        dy = y2 - y1
        distance_squared = dx**2 + dy**2
        distance = sp.sqrt(distance_squared)
        
        # Simplify if possible
        distance_simplified = sp.simplify(distance)
        distance_numeric = distance_simplified.evalf()
        
        points = f"({format_result(x1)}, {format_result(y1)}) aur ({format_result(x2)}, {format_result(y2)})"
        
        if distance_squared == 0:
            return f"**Distance** between {points} = 0 (Same point hai)"
        elif distance_simplified != distance_numeric:
            return f"**Distance** between {points} = √{distance_squared} = {format_result(distance_simplified)} ≈ {format_result(distance_numeric)}"
        else:
            return f"**Distance** between {points} = {format_result(distance_numeric)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Distance calculate nahi hui. Check karo inputs."


@mcp.tool()
@handle_math_error
def midpoint(x1: int | float, y1: int | float,
             x2: int | float, y2: int | float) -> str:
    """
    Calculate the midpoint between two points.
    
    Uses the midpoint formula: M = ((x₁+x₂)/2, (y₁+y₂)/2)
    
    Args:
        x1, y1: Coordinates of the first point.
        x2, y2: Coordinates of the second point.
        
    Returns:
        The midpoint coordinates.
    """
    try:
        # Validate coordinates
        x1 = _validate_coordinate(x1, "x1")
        y1 = _validate_coordinate(y1, "y1")
        x2 = _validate_coordinate(x2, "x2")
        y2 = _validate_coordinate(y2, "y2")
        
        # Calculate midpoint
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        
        # Simplify
        mid_x_simplified = sp.simplify(mid_x)
        mid_y_simplified = sp.simplify(mid_y)
        
        points = f"({format_result(x1)}, {format_result(y1)}) aur ({format_result(x2)}, {format_result(y2)})"
        
        return f"**Midpoint** of {points} = ({format_result(mid_x_simplified)}, {format_result(mid_y_simplified)})"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Midpoint calculate nahi hua. Check karo inputs."


@mcp.tool()
@handle_math_error
def slope_points(x1: int | float, y1: int | float,
                 x2: int | float, y2: int | float) -> str:
    """
    Calculate the slope of a line passing through two points.
    
    Uses the slope formula: m = (y₂-y₁)/(x₂-x₁)
    
    Args:
        x1, y1: Coordinates of the first point.
        x2, y2: Coordinates of the second point.
        
    Returns:
        The slope of the line.
    """
    try:
        # Validate coordinates
        x1 = _validate_coordinate(x1, "x1")
        y1 = _validate_coordinate(y1, "y1")
        x2 = _validate_coordinate(x2, "x2")
        y2 = _validate_coordinate(y2, "y2")
        
        dx = x2 - x1
        dy = y2 - y1
        
        if dx == 0:
            points = f"({format_result(x1)}, {format_result(y1)}) aur ({format_result(x2)}, {format_result(y2)})"
            if dy == 0:
                return f"**Slope**: Undefined (same point hai). Dono points same hain."
            return f"**Slope**: Undefined (vertical line). Points {points} se x = {format_result(x1)} line banti hai."
        
        slope = dy / dx
        slope_simplified = sp.simplify(slope)
        
        points = f"({format_result(x1)}, {format_result(y1)}) aur ({format_result(x2)}, {format_result(y2)})"
        
        if slope == 0:
            return f"**Slope** of line through {points} = 0 (horizontal line)"
        else:
            return f"**Slope** of line through {points} = {format_result(slope_simplified)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Slope calculate nahi hua. Check karo inputs."


@mcp.tool()
@handle_math_error
def area_triangle(x1: int | float, y1: int | float,
                  x2: int | float, y2: int | float,
                  x3: int | float, y3: int | float) -> str:
    """
    Calculate the area of a triangle given its three vertices.
    
    Uses the formula: Area = |x₁(y₂-y₃) + x₂(y₃-y₁) + x₃(y₁-y₂)| / 2
    
    Args:
        x1, y1: Coordinates of the first vertex.
        x2, y2: Coordinates of the second vertex.
        x3, y3: Coordinates of the third vertex.
        
    Returns:
        The area of the triangle.
    """
    try:
        # Validate coordinates
        x1 = _validate_coordinate(x1, "x1")
        y1 = _validate_coordinate(y1, "y1")
        x2 = _validate_coordinate(x2, "x2")
        y2 = _validate_coordinate(y2, "y2")
        x3 = _validate_coordinate(x3, "x3")
        y3 = _validate_coordinate(y3, "y3")
        
        # Calculate area using determinant formula
        area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
        area_simplified = sp.simplify(area)
        
        vertices = f"({format_result(x1)}, {format_result(y1)}), ({format_result(x2)}, {format_result(y2)}), ({format_result(x3)}, {format_result(y3)})"
        
        if area_simplified == 0:
            return f"**Area** of triangle with vertices {vertices} = 0 (Points collinear hain - triangle nahi banti)"
        else:
            return f"**Area** of triangle with vertices {vertices} = {format_result(area_simplified)} square units"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Area calculate nahi hua. Check karo inputs."
