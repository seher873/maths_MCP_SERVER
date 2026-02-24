"""
Constructions Tool - Practical geometry constructions for BSEK Class 9 & 10.
"""

try:
    from ..main import mcp
    from ..utils.exceptions import handle_math_error, ValidationError
except ImportError:
    mcp = None
    def handle_math_error(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    class ValidationError(Exception):
        pass

# Create a dummy decorator if mcp is None
def tool_decorator(func=None):
    def wrapper(f):
        return f
    return wrapper

if mcp is not None:
    tool = mcp.tool
else:
    tool = tool_decorator


# ===========================================
# CLASS 9 CONSTRUCTIONS (Annexure-C Reduced Syllabus)
# ===========================================
CLASS_9_CONSTRUCTIONS: dict[str, dict] = {
    "angle_bisector": {
        "chapter": 11,
        "chapter_name": "Line and Angle Bisectors",
        "type": "Angle Bisector",
        "description": "Kisi bhi angle ko do equal parts mein divide karna.",
        "steps": [
            "Maan lo ∠AOB hai jisko bisect karna hai.",
            "O ko center maan kar koi bhi radius lekar arc draw karo jo OA aur OB ko cut kare (points P aur Q).",
            "Ab P ko center maan kar radius > PQ/2 lekar arc draw karo.",
            "Same radius se Q ko center maan kar dusra arc draw karo jo pehle arc ko cut kare (point R).",
            "O aur R ko join karo.",
            "OR hi angle bisector hai. ∠AOR = ∠ROB."
        ],
        "tips": "Radius hamesha PQ ke half se zyada hona chahiye. Compass ka width change mat karna steps 3 aur 4 mein."
    },
    "perpendicular_bisector": {
        "chapter": 11,
        "chapter_name": "Line and Angle Bisectors",
        "type": "Perpendicular Bisector",
        "description": "Line segment ko do equal parts mein divide karna aur uspar perpendicular khada karna.",
        "steps": [
            "Maan lo line segment AB hai.",
            "A ko center maan kar radius > AB/2 lekar arc draw karo (upar aur neeche).",
            "Same radius se B ko center maan kar arcs draw karo jo pehle arcs ko cut kare (points P aur Q).",
            "P aur Q ko join karo.",
            "PQ hi perpendicular bisector hai. PQ, AB ko midpoint M par 90° par cut karta hai."
        ],
        "tips": "Radius hamesha AB ke half se zyada hona chahiye. Dono sides par arcs draw karo for accuracy."
    },
    "altitude_triangle": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "type": "Altitude of Triangle",
        "description": "Triangle ke vertex se opposite side par perpendicular draw karna.",
        "steps": [
            "Maan lo ΔABC hai aur vertex A se altitude draw karna hai.",
            "A ko center maan kar koi radius lekar arc draw karo jo BC (ya extension) ko do points par cut kare (P aur Q).",
            "P ko center maan kar radius > PQ/2 lekar arc draw karo.",
            "Same radius se Q ko center maan kar dusra arc draw karo jo pehle arc ko cut kare (point R).",
            "A aur R ko join karo jo BC ko D par mile.",
            "AD hi altitude hai. AD ⊥ BC."
        ],
        "tips": "Agar vertex ka opposite side chhota ho toh side ko extend karna pad sakta hai."
    },
    "median_triangle": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "type": "Median of Triangle",
        "description": "Triangle ke vertex ko opposite side ke midpoint se join karna.",
        "steps": [
            "Maan lo ΔABC hai aur vertex A se median draw karna hai.",
            "Pehle BC ka perpendicular bisector draw karo (upar wala method use karke).",
            "Perpendicular bisector jo BC ko M par mile, M midpoint hai.",
            "A aur M ko join karo.",
            "AM hi median hai. BM = MC."
        ],
        "tips": "Median triangle ko do equal area wale parts mein divide karta hai."
    },
    "triangle_sss": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "type": "Triangle Construction (SSS)",
        "description": "Teen sides given hone par triangle construct karna.",
        "steps": [
            "Maan lo sides AB = 5cm, BC = 6cm, AC = 7cm hain.",
            "Base BC = 6cm draw karo.",
            "B ko center maan kar radius = 5cm (AB) lekar arc draw karo.",
            "C ko center maan kar radius = 7cm (AC) lekar arc draw karo jo pehle arc ko cut kare (point A).",
            "A ko B aur C se join karo.",
            "ΔABC hi required triangle hai."
        ],
        "tips": "Pehle longest side ko base banana easier hota hai. Triangle inequality check karo pehle."
    },
    "triangle_sas": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "type": "Triangle Construction (SAS)",
        "description": "Do sides aur included angle given hone par triangle construct karna.",
        "steps": [
            "Maan lo AB = 5cm, BC = 6cm, ∠B = 60° hain.",
            "Base BC = 6cm draw karo.",
            "B par protractor se 60° ka angle draw karo.",
            "Angle ki ray par B se 5cm measure karke point A mark karo.",
            "A aur C ko join karo.",
            "ΔABC hi required triangle hai."
        ],
        "tips": "Protractor ka use carefully karna. Angle ki ray clear aur thin honi chahiye."
    },
    "triangle_asa": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "type": "Triangle Construction (ASA)",
        "description": "Do angles aur included side given hone par triangle construct karna.",
        "steps": [
            "Maan lo ∠B = 45°, ∠C = 60°, BC = 7cm hain.",
            "Base BC = 7cm draw karo.",
            "B par protractor se 45° ka angle draw karo.",
            "C par protractor se 60° ka angle draw karo.",
            "Dono angle rays jo point A par milein.",
            "ΔABC hi required triangle hai."
        ],
        "tips": "Third angle automatically mil jayega (180° - 45° - 60° = 75°)."
    }
}


# ===========================================
# CLASS 10 CONSTRUCTIONS (Annexure-D Reduced Syllabus)
# ===========================================
CLASS_10_CONSTRUCTIONS: dict[str, dict] = {
    "circle_through_points": {
        "chapter": 29,
        "chapter_name": "Practical Geometry - Circles",
        "type": "Circle Through 3 Points",
        "description": "Teen non-collinear points se guzarne wala circle construct karna.",
        "steps": [
            "Maan lo 3 points A, B, C hain.",
            "AB ko join karo aur uska perpendicular bisector draw karo.",
            "BC ko join karo aur uska perpendicular bisector draw karo.",
            "Dono perpendicular bisectors jo point O par milein. O hi center hai.",
            "O ko center maan kar radius = OA lekar circle draw karo.",
            "Yeh circle A, B, C teeno se guzrega."
        ],
        "tips": "Agar points collinear honge toh circle nahi banega. Perpendicular bisectors accurately draw karo."
    },
    "tangent_at_point": {
        "chapter": 29,
        "chapter_name": "Practical Geometry - Circles",
        "type": "Tangent at a Point on Circle",
        "description": "Circle par kisi point par tangent draw karna.",
        "steps": [
            "Maan lo circle ka center O hai aur point P circle par hai.",
            "O aur P ko join karo (radius OP).",
            "P par protractor se 90° ka angle draw karo OP par.",
            "Ya perpendicular bisector method se P par perpendicular draw karo.",
            "Yeh line hi tangent hai jo P par circle ko touch karti hai."
        ],
        "tips": "Tangent hamesha radius par perpendicular hota hai. 90° angle accurately draw karna zaroori hai."
    },
    "tangents_from_external_point": {
        "chapter": 29,
        "chapter_name": "Practical Geometry - Circles",
        "type": "Tangents from External Point",
        "description": "Circle ke bahar ke point se do tangents draw karna.",
        "steps": [
            "Maan lo circle ka center O hai aur external point P hai.",
            "O aur P ko join karo.",
            "OP ka perpendicular bisector draw karo jo OP ko M par mile.",
            "M ko center maan kar radius = OM lekar circle draw karo jo given circle ko do points (A aur B) par cut kare.",
            "P ko A aur B se join karo.",
            "PA aur PB hi required tangents hain."
        ],
        "tips": "Dono tangents equal length ke honge. Construction accurate honi chahiye for tangency."
    },
    "chord_bisector": {
        "chapter": 25,
        "chapter_name": "Chords of Circle",
        "type": "Perpendicular from Center to Chord",
        "description": "Center se chord par perpendicular draw karna jo chord ko bisect karta hai.",
        "steps": [
            "Maan lo circle mein chord AB hai aur center O hai.",
            "O ko A aur B se join karo.",
            "O se AB par perpendicular draw karo (using compass method).",
            "Perpendicular jo AB ko M par mile.",
            "M, AB ka midpoint hai. AM = MB."
        ],
        "tips": "Theorem: Perpendicular from center bisects the chord. Verify by measuring."
    }
}


# ===========================================
# HELPER FUNCTIONS
# ===========================================

VALID_CLASS_LEVELS = ["9", "10", None]

VALID_CONSTRUCTION_TYPES_CLASS_9 = list(CLASS_9_CONSTRUCTIONS.keys())
VALID_CONSTRUCTION_TYPES_CLASS_10 = list(CLASS_10_CONSTRUCTIONS.keys())
ALL_CONSTRUCTION_TYPES = list(CLASS_9_CONSTRUCTIONS.keys()) + list(CLASS_10_CONSTRUCTIONS.keys())


def _validate_class_level(class_level: str | None) -> str | None:
    """Validate class_level parameter."""
    if class_level is None:
        return None
    if class_level not in ["9", "10"]:
        raise ValidationError(
            f"Invalid class_level '{class_level}'. Valid values: '9', '10', ya None."
        )
    return class_level


def _get_construction_data(construction_type: str, class_level: str | None) -> dict | None:
    """Get construction data filtered by class level."""
    if class_level == "9":
        return CLASS_9_CONSTRUCTIONS.get(construction_type)
    elif class_level == "10":
        return CLASS_10_CONSTRUCTIONS.get(construction_type)
    else:
        all_constructions = {**CLASS_9_CONSTRUCTIONS, **CLASS_10_CONSTRUCTIONS}
        return all_constructions.get(construction_type)


def _get_class_from_chapter(chapter: int) -> str:
    """Determine class level from chapter number."""
    class_9_chapters = [9, 10, 11, 12, 13, 16]
    class_10_chapters = [24, 25, 26, 27, 29, 30]
    
    if chapter in class_9_chapters:
        return "9"
    elif chapter in class_10_chapters:
        return "10"
    return "Unknown"


# ===========================================
# MCP TOOLS
# ===========================================

@tool()
@handle_math_error
def explain_construction(
    construction_type: str,
    class_level: str | None = None
) -> str:
    """
    Get step-by-step guide for a geometric construction.
    
    Args:
        construction_type: Type of construction (e.g., "angle_bisector", "perpendicular_bisector", 
                          "altitude_triangle", "median_triangle", "triangle_sss", "triangle_sas",
                          "circle_through_points", "tangent_at_point", "tangents_from_external_point").
        class_level: Filter by class - "9", "10", or None for all.
        
    Returns:
        Step-by-step construction guide with tips.
    """
    try:
        # Validate class_level
        class_level = _validate_class_level(class_level)
        
        if not construction_type or not construction_type.strip():
            return (
                "Error: Construction type required hai.\n\n"
                "Examples: 'angle_bisector', 'perpendicular_bisector', 'triangle_sss', "
                "'circle_through_points', 'tangent_at_point'"
            )
        
        construction_key = construction_type.lower().strip().replace(" ", "_").replace("-", "_")
        
        # Get construction data
        construction_data = _get_construction_data(construction_key, class_level)
        
        if construction_data is None:
            # Suggest valid types
            if class_level == "9":
                valid = VALID_CONSTRUCTION_TYPES_CLASS_9
            elif class_level == "10":
                valid = VALID_CONSTRUCTION_TYPES_CLASS_10
            else:
                valid = ALL_CONSTRUCTION_TYPES
            
            return (
                f"Error: Construction '{construction_type}' available nahi hai.\n\n"
                f"Valid types: {valid}"
            )
        
        # Determine actual class
        actual_class = _get_class_from_chapter(construction_data['chapter'])
        
        # Format output
        output = f"**Construction: {construction_data['type']}** (Class {actual_class})\n\n"
        output += f"**Chapter {construction_data['chapter']}: {construction_data['chapter_name']}**\n\n"
        output += f"**Description**: {construction_data['description']}\n\n"
        output += "**Steps**:\n\n"
        
        for i, step in enumerate(construction_data['steps'], 1):
            output += f"  **Step {i}**: {step}\n\n"
        
        output += f"**Tips**: {construction_data.get('tips', 'Carefully draw arcs and lines for accuracy.')}"
        
        return output.strip()
    
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: Construction explain karne mein problem hui. Check karo inputs."


@tool()
@handle_math_error
def list_constructions(class_level: str | None = None) -> str:
    """
    List all available constructions for a class level.
    
    Args:
        class_level: Filter by class - "9", "10", or None for all.
        
    Returns:
        List of available constructions.
    """
    try:
        # Validate class_level
        class_level = _validate_class_level(class_level)
        
        if class_level == "9":
            constructions = CLASS_9_CONSTRUCTIONS
        elif class_level == "10":
            constructions = CLASS_10_CONSTRUCTIONS
        else:
            constructions = {**CLASS_9_CONSTRUCTIONS, **CLASS_10_CONSTRUCTIONS}
        
        if not constructions:
            return "Error: Koi constructions available nahi hain."
        
        output = "**Available Constructions**\n\n"
        
        if class_level:
            output += f"_Class {class_level} Syllabus_\n\n"
        
        for key, data in constructions.items():
            output += f"  - **{key}**: {data['type']} (Chapter {data['chapter']})\n"
        
        output += "\n_Use `explain_construction(construction_type)` for detailed steps._"
        
        return output.strip()
    
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: Constructions list karne mein problem hui."
