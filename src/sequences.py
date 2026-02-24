"""
Sequences Tools - Arithmetic and Geometric Progressions.

Provides sequence calculations.
"""

from fastmcp import FastMCP
import sympy as sp
import math

from .main import mcp
from .utils.helpers import format_result, validate_positive_integer
from .utils.exceptions import handle_math_error, CalculationError, ValidationError


@mcp.tool()
@handle_math_error
def arithmetic_sequence(a: int | float, d: int | float,
                        n: int | None = None, term: int | None = None,
                        sum_n: int | None = None) -> str:
    """
    Calculate terms and sum of an Arithmetic Progression (AP).
    
    AP mein consecutive terms ka difference constant hota hai.
    Formula: aₙ = a + (n-1)d, Sₙ = n/2 [2a + (n-1)d]
    
    Args:
        a: First term.
        d: Common difference.
        n: Number of terms (for generating sequence).
        term: Find specific term number (e.g., 10th term).
        sum_n: Find sum of first n terms.
        
    Returns:
        Requested calculation result.
    """
    try:
        # Validate required parameters
        if a is None or d is None:
            return "Error: First term (a) aur common difference (d) dono required hain."
        
        # Parse a and d
        try:
            a = float(a) if isinstance(a, str) else a
            d = float(d) if isinstance(d, str) else d
        except (ValueError, TypeError):
            return f"Error: Values '{a}' aur '{d}' valid numbers nahi hain."
        
        results = []
        
        # Generate sequence if n is provided
        if n is not None:
            try:
                n = validate_positive_integer(n, "n (number of terms)")
            except ValidationError as e:
                return str(e)
            
            if n > 20:
                n_display = 20
                results.append(f"(First 20 terms dikhaye ja rahe hain, total {n} terms hain)")
            else:
                n_display = n
            
            sequence = [a + (i * d) for i in range(n_display)]
            seq_str = ", ".join(format_result(sp.simplify(val)) for val in sequence)
            results.append(f"**AP Sequence**: {seq_str}")
        
        # Find specific term
        if term is not None:
            try:
                term = validate_positive_integer(term, "term number")
            except ValidationError as e:
                return str(e)
            
            nth_term = a + (term - 1) * d
            suffix = "th"
            if term % 10 == 1 and term != 11:
                suffix = "st"
            elif term % 10 == 2 and term != 12:
                suffix = "nd"
            elif term % 10 == 3 and term != 13:
                suffix = "rd"
            results.append(f"**{term}{suffix} Term**: a_{term} = {format_result(sp.simplify(nth_term))}")
        
        # Find sum
        if sum_n is not None:
            try:
                sum_n = validate_positive_integer(sum_n, "sum_n")
            except ValidationError as e:
                return str(e)
            
            sum_val = (sum_n / 2) * (2 * a + (sum_n - 1) * d)
            results.append(f"**Sum of {sum_n} terms**: S_{sum_n} = {format_result(sp.simplify(sum_val))}")
        
        if not results:
            return "Error: Kuch to specify karo: n (sequence), term (nth term), ya sum_n (sum)."
        
        return "\n".join(results)
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: AP calculation mein kuch galat hai."


@mcp.tool()
@handle_math_error
def geometric_sequence(a: int | float, r: int | float,
                       n: int | None = None, term: int | None = None,
                       sum_n: int | None = None) -> str:
    """
    Calculate terms and sum of a Geometric Progression (GP).
    
    GP mein consecutive terms ka ratio constant hota hai.
    Formula: aₙ = a × r^(n-1), Sₙ = a(rⁿ - 1)/(r - 1) for r ≠ 1
    
    Args:
        a: First term.
        r: Common ratio.
        n: Number of terms (for generating sequence).
        term: Find specific term number (e.g., 5th term).
        sum_n: Find sum of first n terms.
        
    Returns:
        Requested calculation result.
    """
    try:
        # Validate required parameters
        if a is None or r is None:
            return "Error: First term (a) aur common ratio (r) dono required hain."
        
        # Parse a and r
        try:
            a = float(a) if isinstance(a, str) else a
            r = float(r) if isinstance(r, str) else r
        except (ValueError, TypeError):
            return f"Error: Values '{a}' aur '{r}' valid numbers nahi hain."
        
        if r == 0:
            return "Error: Common ratio (r) zero nahi ho sakta."
        
        results = []
        
        # Generate sequence if n is provided
        if n is not None:
            try:
                n = validate_positive_integer(n, "n (number of terms)")
            except ValidationError as e:
                return str(e)
            
            if n > 20:
                n_display = 20
                results.append(f"(First 20 terms dikhaye ja rahe hain, total {n} terms hain)")
            else:
                n_display = n
            
            try:
                sequence = [a * (r ** i) for i in range(n_display)]
                seq_str = ", ".join(format_result(sp.simplify(val)) for val in sequence)
                results.append(f"**GP Sequence**: {seq_str}")
            except OverflowError:
                return f"Error: Result too large hai. Smaller n ya r try karo."
        
        # Find specific term
        if term is not None:
            try:
                term = validate_positive_integer(term, "term number")
            except ValidationError as e:
                return str(e)
            
            try:
                nth_term = a * (r ** (term - 1))
                suffix = "th"
                if term % 10 == 1 and term != 11:
                    suffix = "st"
                elif term % 10 == 2 and term != 12:
                    suffix = "nd"
                elif term % 10 == 3 and term != 13:
                    suffix = "rd"
                results.append(f"**{term}{suffix} Term**: a_{term} = {format_result(sp.simplify(nth_term))}")
            except OverflowError:
                return f"Error: Term {term} ka value too large hai."
        
        # Find sum
        if sum_n is not None:
            try:
                sum_n = validate_positive_integer(sum_n, "sum_n")
            except ValidationError as e:
                return str(e)
            
            if r == 1:
                sum_val = a * sum_n
                results.append(f"**Sum of {sum_n} terms**: S_{sum_n} = {format_result(sp.simplify(sum_val))} (r=1)")
            else:
                try:
                    sum_val = a * (r ** sum_n - 1) / (r - 1)
                    results.append(f"**Sum of {sum_n} terms**: S_{sum_n} = {format_result(sp.simplify(sum_val))}")
                except OverflowError:
                    return f"Error: Sum calculate nahi hua (value too large)."
        
        if not results:
            return "Error: Kuch to specify karo: n (sequence), term (nth term), ya sum_n (sum)."
        
        return "\n".join(results)
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: GP calculation mein kuch galat hai."


@mcp.tool()
@handle_math_error
def find_ap(a1: int | float | None = None,
            a2: int | float | None = None,
            an: int | float | None = None,
            n: int | None = None,
            d: int | float | None = None) -> str:
    """
    Find unknown values in an Arithmetic Progression.
    
    Provide any 3 known values to find the unknowns.
    
    Args:
        a1: First term.
        a2: Second term (helps find d).
        an: nth term value.
        n: Term number.
        d: Common difference.
        
    Returns:
        Values of unknowns.
    """
    try:
        # Parse values
        def parse_val(v, name):
            if v is None:
                return None
            try:
                return float(v) if isinstance(v, str) else v
            except (ValueError, TypeError):
                raise ValidationError(f"{name} valid number nahi hai: '{v}'")
        
        a1 = parse_val(a1, "a1 (first term)")
        a2 = parse_val(a2, "a2 (second term)")
        an = parse_val(an, "an (nth term)")
        d = parse_val(d, "d (common difference)")
        
        # n should be positive integer
        def parse_n(v):
            if v is None:
                return None
            try:
                n_val = int(v)
                if n_val <= 0:
                    raise ValidationError(f"n positive hona chahiye (got {n_val}).")
                return n_val
            except (ValueError, TypeError):
                raise ValidationError(f"n valid integer nahi hai: '{v}'")
        
        n = parse_n(n)
        
        known_count = sum(1 for v in [a1, a2, an, n, d] if v is not None)
        
        if known_count < 3:
            return f"Error: Kam se kam 3 values do unknowns find karne ke liye. (Abhi {known_count} hain)"
        
        results = []
        
        # Find d from a1 and a2
        if a1 is not None and a2 is not None and d is None:
            d = a2 - a1
            results.append(f"**Common Difference (d)**: {format_result(sp.simplify(d))}")
        
        # Find an given a1, d, n
        if a1 is not None and d is not None and n is not None and an is None:
            an = a1 + (n - 1) * d
            results.append(f"**{n}th Term (a_{n})**: {format_result(sp.simplify(an))}")
        
        # Find n given a1, d, an
        if a1 is not None and d is not None and an is not None and n is None:
            if d == 0:
                if a1 == an:
                    return "Error: d=0 aur a1=an hai, n koi bhi ho sakta hai (infinite solutions)."
                else:
                    return "Error: d=0 hai par a1≠an, koi solution nahi hai."
            n_calc = (an - a1) / d + 1
            if n_calc != int(n_calc):
                results.append(f"**Term Number (n)**: {format_result(n_calc)} (note: integer nahi hai, check karo values)")
            else:
                results.append(f"**Term Number (n)**: {int(n_calc)}")
        
        # Find a1 given d, n, an
        if d is not None and n is not None and an is not None and a1 is None:
            a1 = an - (n - 1) * d
            results.append(f"**First Term (a1)**: {format_result(sp.simplify(a1))}")
        
        # Find a1 given a2 and d
        if a1 is None and a2 is not None and d is not None:
            a1 = a2 - d
            results.append(f"**First Term (a1)**: {format_result(sp.simplify(a1))}")
        
        if not results:
            return "Error: Valid combination of values do. Try: a1+a2+n, a1+d+n, a1+d+an, etc."
        
        return "\n".join(results)
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: AP problem solve nahi hui."


@mcp.tool()
@handle_math_error
def find_gp(a1: int | float | None = None,
            a2: int | float | None = None,
            an: int | float | None = None,
            n: int | None = None,
            r: int | float | None = None) -> str:
    """
    Find unknown values in a Geometric Progression.
    
    Provide any 3 known values to find the unknowns.
    
    Args:
        a1: First term.
        a2: Second term (helps find r).
        an: nth term value.
        n: Term number.
        r: Common ratio.
        
    Returns:
        Values of unknowns.
    """
    try:
        # Parse values
        def parse_val(v, name):
            if v is None:
                return None
            try:
                return float(v) if isinstance(v, str) else v
            except (ValueError, TypeError):
                raise ValidationError(f"{name} valid number nahi hai: '{v}'")
        
        a1 = parse_val(a1, "a1 (first term)")
        a2 = parse_val(a2, "a2 (second term)")
        an = parse_val(an, "an (nth term)")
        r = parse_val(r, "r (common ratio)")
        
        # n should be positive integer
        def parse_n(v):
            if v is None:
                return None
            try:
                n_val = int(v)
                if n_val <= 0:
                    raise ValidationError(f"n positive hona chahiye (got {n_val}).")
                return n_val
            except (ValueError, TypeError):
                raise ValidationError(f"n valid integer nahi hai: '{v}'")
        
        n = parse_n(n)
        
        known_count = sum(1 for v in [a1, a2, an, n, r] if v is not None)
        
        if known_count < 3:
            return f"Error: Kam se kam 3 values do unknowns find karne ke liye. (Abhi {known_count} hain)"
        
        results = []
        
        # Find r from a1 and a2
        if a1 is not None and a2 is not None and r is None:
            if a1 == 0:
                return "Error: a1=0 hai, ratio determine nahi ho sakta."
            r = a2 / a1
            results.append(f"**Common Ratio (r)**: {format_result(sp.simplify(r))}")
        
        # Find an given a1, r, n
        if a1 is not None and r is not None and n is not None and an is None:
            try:
                an = a1 * (r ** (n - 1))
                results.append(f"**{n}th Term (a_{n})**: {format_result(sp.simplify(an))}")
            except OverflowError:
                return f"Error: Result too large hai."
        
        # Find n given a1, r, an (requires logarithms, approximate)
        if a1 is not None and r is not None and an is not None and n is None:
            if r <= 0 or r == 1 or a1 == 0:
                return "Error: n calculate karne ke liye valid values chahiye (r>0, r≠1, a1≠0)."
            if an == 0:
                return "Error: an=0 hai, n determine nahi ho sakta."
            # n = log(an/a1) / log(r) + 1
            try:
                n_approx = math.log(abs(an/a1)) / math.log(abs(r)) + 1
                results.append(f"**Term Number (n)**: ≈ {format_result(n_approx)} (approximate)")
            except (ValueError, ZeroDivisionError):
                return "Error: n calculate nahi hua (log domain error)."
        
        # Find a1 given r, n, an
        if r is not None and n is not None and an is not None and a1 is None:
            if r == 0:
                return "Error: r=0 hai, a1 determine nahi ho sakta."
            try:
                a1 = an / (r ** (n - 1))
                results.append(f"**First Term (a1)**: {format_result(sp.simplify(a1))}")
            except (OverflowError, ZeroDivisionError):
                return "Error: a1 calculate nahi hua."
        
        # Find a1 given a2 and r
        if a1 is None and a2 is not None and r is not None:
            if r == 0:
                return "Error: r=0 hai, a1 determine nahi ho sakta."
            a1 = a2 / r
            results.append(f"**First Term (a1)**: {format_result(sp.simplify(a1))}")
        
        if not results:
            return "Error: Valid combination of values do. Try: a1+a2+n, a1+r+n, a1+r+an, etc."
        
        return "\n".join(results)
    except ValidationError as e:
        return str(e)
    except CalculationError as e:
        return str(e)
    except Exception:
        return f"Error: GP problem solve nahi hui."
