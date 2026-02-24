"""
Definitions Tool - Mathematical definitions and explanations.

Provides definitions for mathematical terms and concepts.
"""

from fastmcp import FastMCP

from .main import mcp
from .utils.exceptions import handle_math_error


DEFINITIONS = {
    # Algebra
    "variable": "Variable ek symbol (jaise x, y) hai jo unknown value represent karta hai.",
    "constant": "Constant ek fixed value hai jo change nahi hoti (jaise 5, π).",
    "coefficient": "Coefficient variable ke saath multiply hone wali number hai (jaise 3x mein 3).",
    "term": "Term expression ka ek part hai jo + ya - se separated hota hai.",
    "expression": "Expression numbers, variables, aur operators ka combination hai (jaise 2x + 3).",
    "equation": "Equation do expressions ko '=' se connect karti hai (jaise 2x + 3 = 7).",
    "polynomial": "Polynomial multiple terms ka expression hai jisme variables ki powers hoti hain.",
    "linear equation": "Linear equation jisme variable ki highest power 1 hoti hai (jaise ax + b = 0).",
    "quadratic equation": "Quadratic equation jisme variable ki highest power 2 hoti hai (jaise ax² + bx + c = 0).",
    "factor": "Factor ek number ya expression hai jo dusre number/expression ko divide karta hai.",
    "factorization": "Factorization expression ko factors ke product mein todne ka process hai.",
    
    # Arithmetic
    "integer": "Integer positive, negative, ya zero whole number hai (jaise -3, 0, 5).",
    "rational number": "Rational number p/q form mein likha ja sakta hai jahan p, q integers hain aur q ≠ 0.",
    "irrational number": "Irrational number ko p/q form mein nahi likha ja sakta (jaise √2, π).",
    "prime number": "Prime number 1 se bada number hai jiske sirf 2 factors hote hain: 1 aur khud.",
    "composite number": "Composite number 1 se bada number hai jiske 2 se zyada factors hote hain.",
    "lcm": "LCM (Least Common Multiple) do ya zyada numbers ka sabse chhota common multiple hai.",
    "hcf": "HCF (Highest Common Factor) do ya zyada numbers ka sabse bada common factor hai.",
    "gcd": "GCD (Greatest Common Divisor) HCF ka dusra naam hai.",
    
    # Geometry
    "point": "Point location ka ek exact position hai, jiska koi size nahi hota.",
    "line": "Line infinite points ka straight collection hai jo dono directions mein extend hoti hai.",
    "line segment": "Line segment do points ke beech ki straight line hai.",
    "ray": "Ray ek endpoint se start hokar infinite extend hoti hai.",
    "angle": "Angle do rays ka common endpoint se bana figure hai.",
    "triangle": "Triangle 3 sides aur 3 angles wala polygon hai.",
    "quadrilateral": "Quadrilateral 4 sides wala polygon hai.",
    "circle": "Circle ek fixed point (center) se equal distance pe sabhi points ka set hai.",
    "radius": "Radius center se circle ke kisi point tak ki distance hai.",
    "diameter": "Diameter circle ko do equal parts mein divide karne wali line hai (2 × radius).",
    "circumference": "Circumference circle ki boundary ki length hai (2πr).",
    "area": "Area kisi shape ke andar ka space hai.",
    "perimeter": "Perimeter shape ki boundary ki total length hai.",
    "distance formula": "Distance formula do points (x₁,y₁) aur (x₂,y₂) ke beech ki distance nikalta hai: √[(x₂-x₁)² + (y₂-y₁)²]",
    "midpoint formula": "Midpoint formula do points ka middle point deta hai: ((x₁+x₂)/2, (y₁+y₂)/2)",
    
    # Trigonometry
    "trigonometry": "Trigonometry triangles aur angles ka study hai.",
    "sine": "Sine (sin) = opposite/hypotenuse (right triangle mein).",
    "cosine": "Cosine (cos) = adjacent/hypotenuse (right triangle mein).",
    "tangent": "Tangent (tan) = opposite/adjacent = sin/cos.",
    "cotangent": "Cotangent (cot) = 1/tan = adjacent/opposite.",
    "secant": "Secant (sec) = 1/cos = hypotenuse/adjacent.",
    "cosecant": "Cosecant (cosec) = 1/sin = hypotenuse/opposite.",
    "pythagorean identity": "sin²θ + cos²θ = 1 (fundamental trig identity).",
    
    # Matrices
    "matrix": "Matrix rows aur columns mein arrange numbers ka rectangular array hai.",
    "determinant": "Determinant matrix se related ek special value hai jo matrix ke properties batati hai.",
    "identity matrix": "Identity matrix diagonal mein 1 aur baaki jagah 0 wali square matrix hai.",
    "transpose": "Transpose matrix ki rows aur columns interchange karne se banti hai.",
    
    # Sequences
    "sequence": "Sequence numbers ka ordered list hai jo ek pattern follow karta hai.",
    "arithmetic progression": "AP mein consecutive terms ka difference constant hota hai (jaise 2, 5, 8, 11...).",
    "geometric progression": "GP mein consecutive terms ka ratio constant hota hai (jaise 2, 6, 18, 54...).",
    "common difference": "AP mein consecutive terms ka difference (d = a₂ - a₁).",
    "common ratio": "GP mein consecutive terms ka ratio (r = a₂/a₁).",
    
    # Proportion
    "ratio": "Ratio do quantities ka comparison hai (jaise a:b ya a/b).",
    "proportion": "Proportion statement hai ki do ratios equal hain (jaise a:b = c:d).",
    "direct proportion": "Direct proportion mein ek quantity badhne se dusri bhi badhti hai.",
    "inverse proportion": "Inverse proportion mein ek quantity badhne se dusri ghatti hai.",
}


@mcp.tool()
@handle_math_error
def get_definition(term: str) -> str:
    """
    Get the definition of a mathematical term.
    
    Args:
        term: The mathematical term to look up.
        
    Returns:
        Definition of the term in Hinglish.
    """
    if not term or not term.strip():
        return "Error: Term khali nahi ho sakta. Koi mathematical term do."
    
    term_lower = term.lower().strip()
    
    # Direct match
    if term_lower in DEFINITIONS:
        return f"**{term}**: {DEFINITIONS[term_lower]}"
    
    # Try partial match
    matches = []
    for key, value in DEFINITIONS.items():
        if term_lower in key or key in term_lower:
            matches.append((key, value))
    
    if matches:
        # Return first match
        key, value = matches[0]
        return f"**{key.title()}**: {value}"
    
    # No match - suggest some terms
    suggestions = list(DEFINITIONS.keys())[:10]
    suggestions_str = ", ".join(suggestions)
    return f"Sorry, '{term}' ki definition available nahi hai. Try karo: {suggestions_str}, etc."
