"""
Custom exceptions for MyMCPMaths.

Provides student-friendly error handling.
"""


class MathError(Exception):
    """Base class for all math-related errors."""
    pass


class ParseError(MathError):
    """Error when parsing expression/equation fails."""
    pass


class ValidationError(MathError):
    """Error when input validation fails."""
    pass


class CalculationError(MathError):
    """Error when calculation fails."""
    pass


def handle_math_error(func):
    """
    Decorator to handle math errors gracefully.
    
    Catches exceptions and returns student-friendly error messages.
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ParseError as e:
            return f"Error: {str(e)}"
        except ValidationError as e:
            return f"Error: {str(e)}"
        except CalculationError as e:
            return f"Error: {str(e)}"
        except ValueError as e:
            return f"Error: Invalid input - {str(e)}"
        except ZeroDivisionError:
            return "Error: Zero se divide nahi ho sakta!"
        except TypeError as e:
            return f"Error: Type mismatch - sahi values do."
        except Exception as e:
            # Generic fallback - don't expose technical details
            return f"Error: Calculation mein kuch galat hai. Check karo inputs."
    
    return wrapper
