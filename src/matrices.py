"""
Matrices Tools - Matrix operations (determinant, multiply, etc.).

Provides safe matrix calculations.
"""

from fastmcp import FastMCP
import sympy as sp

from .main import mcp
from .utils.helpers import format_result, validate_matrix
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


def _parse_matrix_value(value) -> int | float:
    """Parse a matrix element value."""
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        try:
            if '.' in value:
                return float(value)
            return int(value)
        except ValueError:
            raise ValidationError(f"Matrix element '{value}' valid number nahi hai.")
    try:
        return float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"Matrix element '{value}' valid number nahi hai.")


@mcp.tool()
@handle_math_error
def matrix_determinant(matrix: list[list[int | float]]) -> str:
    """
    Calculate the determinant of a square matrix.
    
    Args:
        matrix: A 2D list representing the square matrix.
        
    Returns:
        The determinant value.
    """
    try:
        # Validate input
        if matrix is None:
            return "Error: Matrix required hai (None nahi ho sakta)."
        
        if not isinstance(matrix, list):
            return "Error: Matrix list honi chahiye."
        
        if not matrix or not matrix[0]:
            return "Error: Matrix empty nahi ho sakta."
        
        rows, cols = validate_matrix(matrix, "Matrix")
        
        if rows != cols:
            return f"Error: Determinant sirf square matrix ke liye hota hai. Given: {rows}x{cols} matrix."
        
        # Parse and validate all elements
        try:
            parsed_matrix = [[_parse_matrix_value(val) for val in row] for row in matrix]
        except ValidationError as e:
            return str(e)
        
        # Create sympy matrix
        sp_matrix = sp.Matrix(parsed_matrix)
        
        # Calculate determinant
        try:
            det = sp_matrix.det()
            det_simplified = sp.simplify(det)
        except Exception:
            return "Error: Determinant calculate nahi hua. Matrix elements check karo."
        
        size = rows
        return f"**Determinant** of {size}x{size} matrix = {format_result(det_simplified)}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Determinant calculate nahi hua. Check karo matrix syntax."


@mcp.tool()
@handle_math_error
def matrix_multiply(matrix1: list[list[int | float]],
                    matrix2: list[list[int | float]]) -> str:
    """
    Multiply two matrices.
    
    Args:
        matrix1: First matrix (2D list).
        matrix2: Second matrix (2D list).
        
    Returns:
        The product matrix.
    """
    try:
        # Validate inputs
        if matrix1 is None or matrix2 is None:
            return "Error: Dono matrices required hain (None nahi ho sakte)."
        
        if not isinstance(matrix1, list) or not isinstance(matrix2, list):
            return "Error: Dono matrices lists honi chahiye."
        
        if not matrix1 or not matrix1[0] or not matrix2 or not matrix2[0]:
            return "Error: Matrices empty nahi ho sakte."
        
        rows1, cols1 = validate_matrix(matrix1, "Matrix1")
        rows2, cols2 = validate_matrix(matrix2, "Matrix2")
        
        # Check multiplication is possible
        if cols1 != rows2:
            return f"Error: Matrix multiplication possible nahi hai. Matrix1: {rows1}x{cols1}, Matrix2: {rows2}x{cols2}. (Matrix1 columns != Matrix2 rows)"
        
        # Parse and validate all elements
        try:
            parsed_m1 = [[_parse_matrix_value(val) for val in row] for row in matrix1]
            parsed_m2 = [[_parse_matrix_value(val) for val in row] for row in matrix2]
        except ValidationError as e:
            return str(e)
        
        # Create sympy matrices
        sp_m1 = sp.Matrix(parsed_m1)
        sp_m2 = sp.Matrix(parsed_m2)
        
        # Multiply
        try:
            result = sp_m1 * sp_m2
        except Exception:
            return "Error: Matrix multiplication nahi hua. Elements check karo."
        
        # Format result
        result_list = result.tolist()
        result_str = "\n".join(str([format_result(val) for val in row]) for row in result_list)
        
        return f"**Product** ({rows1}x{cols1}) × ({rows2}x{cols2}) = ({rows1}x{cols2}) matrix:\n{result_str}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Matrix multiplication nahi hua. Check karo inputs."


@mcp.tool()
@handle_math_error
def matrix_transpose(matrix: list[list[int | float]]) -> str:
    """
    Calculate the transpose of a matrix.
    
    Args:
        matrix: A 2D list representing the matrix.
        
    Returns:
        The transposed matrix.
    """
    try:
        # Validate input
        if matrix is None:
            return "Error: Matrix required hai (None nahi ho sakta)."
        
        if not isinstance(matrix, list):
            return "Error: Matrix list honi chahiye."
        
        if not matrix or not matrix[0]:
            return "Error: Matrix empty nahi ho sakta."
        
        rows, cols = validate_matrix(matrix, "Matrix")
        
        # Parse and validate all elements
        try:
            parsed_matrix = [[_parse_matrix_value(val) for val in row] for row in matrix]
        except ValidationError as e:
            return str(e)
        
        # Create sympy matrix and transpose
        sp_matrix = sp.Matrix(parsed_matrix)
        result = sp_matrix.T
        
        # Format result
        result_list = result.tolist()
        result_str = "\n".join(str([format_result(val) for val in row]) for row in result_list)
        
        return f"**Transpose** of {rows}x{cols} matrix = {cols}x{rows} matrix:\n{result_str}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Transpose nahi hua. Check karo matrix syntax."


@mcp.tool()
@handle_math_error
def matrix_add(matrix1: list[list[int | float]],
               matrix2: list[list[int | float]]) -> str:
    """
    Add two matrices of the same dimensions.
    
    Args:
        matrix1: First matrix (2D list).
        matrix2: Second matrix (2D list).
        
    Returns:
        The sum matrix.
    """
    try:
        # Validate inputs
        if matrix1 is None or matrix2 is None:
            return "Error: Dono matrices required hain (None nahi ho sakte)."
        
        if not isinstance(matrix1, list) or not isinstance(matrix2, list):
            return "Error: Dono matrices lists honi chahiye."
        
        if not matrix1 or not matrix1[0] or not matrix2 or not matrix2[0]:
            return "Error: Matrices empty nahi ho sakte."
        
        rows1, cols1 = validate_matrix(matrix1, "Matrix1")
        rows2, cols2 = validate_matrix(matrix2, "Matrix2")
        
        if rows1 != rows2 or cols1 != cols2:
            return f"Error: Matrix addition possible nahi hai. Different dimensions: {rows1}x{cols1} aur {rows2}x{cols2}."
        
        # Parse and validate all elements
        try:
            parsed_m1 = [[_parse_matrix_value(val) for val in row] for row in matrix1]
            parsed_m2 = [[_parse_matrix_value(val) for val in row] for row in matrix2]
        except ValidationError as e:
            return str(e)
        
        # Create sympy matrices
        sp_m1 = sp.Matrix(parsed_m1)
        sp_m2 = sp.Matrix(parsed_m2)
        
        # Add
        try:
            result = sp_m1 + sp_m2
        except Exception:
            return "Error: Matrix addition nahi hua. Elements check karo."
        
        # Format result
        result_list = result.tolist()
        result_str = "\n".join(str([format_result(val) for val in row]) for row in result_list)
        
        return f"**Sum** of matrices:\n{result_str}"
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: Matrix addition nahi hua. Check karo inputs."
