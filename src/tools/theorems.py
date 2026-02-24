"""
Theorems Tool - Geometry theorems for BSEK Class 9 & 10.

Provides theorem statements, proofs, and explanations.
"""

try:
    from ..main import mcp
    from ..utils.exceptions import handle_math_error, ValidationError
except ImportError:
    # Fallback for direct testing without MCP server
    mcp = None
    def handle_math_error(func):
        return func
    class ValidationError(Exception):
        pass

# Create a dummy decorator if mcp is None
def tool_decorator(func=None):
    """Dummy decorator for testing without MCP server."""
    def wrapper(f):
        return f
    if func is None:
        return wrapper
    return func

if mcp is not None:
    tool = mcp.tool
else:
    tool = tool_decorator


# ===========================================
# CLASS 9 THEOREMS (Annexure-C Reduced Syllabus)
# ===========================================
CLASS_9_THEOREMS: dict[int, dict] = {
    9: {
        "chapter_name": "Congruent Triangles",
        "theorems": [
            {
                "id": "9.1.1",
                "name": "SAS Congruence",
                "statement": "Do triangles congruent hote hain agar unke do sides aur included angle equal hon.",
                "proof_steps": [
                    "Maan lo do triangles ABC aur DEF hain.",
                    "AB = DE, AC = DF, aur ∠A = ∠D (given).",
                    "Triangle ABC ko DEF par superimpose karo.",
                    "AB, DE par fall karega (equal sides).",
                    "AC, DF par fall karega (equal sides aur angle).",
                    "Isliye, triangles completely overlap karte hain.",
                    "Therefore, ΔABC ≅ ΔDEF (SAS Postulate)."
                ]
            },
            {
                "id": "9.1.2",
                "name": "ASA Congruence",
                "statement": "Do triangles congruent hote hain agar unke do angles aur included side equal hon.",
                "proof_steps": [
                    "Maan lo triangles ABC aur DEF hain.",
                    "∠B = ∠E, ∠C = ∠F, aur BC = EF (given).",
                    "Triangle ABC ko utha kar DEF par rakho.",
                    "BC, EF par fall karega (equal side).",
                    "Angles equal hone se BA aur CA, ED aur FD par fall karenge.",
                    "Isliye, triangles congruent hain.",
                    "Therefore, ΔABC ≅ ΔDEF (ASA Postulate)."
                ]
            },
            {
                "id": "9.1.3",
                "name": "SSS Congruence",
                "statement": "Do triangles congruent hote hain agar unke teeno sides equal hon.",
                "proof_steps": [
                    "Maan lo triangles ABC aur DEF hain jahan AB=DE, BC=EF, AC=DF.",
                    "Triangle ABC ko DEF ke paas le jao.",
                    "BC ko EF par rakho (equal sides).",
                    "AB = DE hone se point A, D se equal distance par hoga.",
                    "AC = DF hone se point A, F se bhi equal distance par hoga.",
                    "Isliye A aur D same point hain.",
                    "Therefore, ΔABC ≅ ΔDEF (SSS)."
                ]
            },
            {
                "id": "9.1.4",
                "name": "RHS Congruence",
                "statement": "Do right triangles congruent hote hain agar hypotenuse aur ek side equal ho.",
                "proof_steps": [
                    "Maan lo right triangles ABC aur DEF hain (∠B = ∠E = 90°).",
                    "AC = DF (hypotenuse) aur BC = EF (ek side).",
                    "Triangle ABC ko DEF par superimpose karo.",
                    "BC, EF par fall karega.",
                    "Right angle hone se AB, DE direction mein hoga.",
                    "Hypotenuse equal hone se A aur D coincide karenge.",
                    "Therefore, ΔABC ≅ ΔDEF (RHS)."
                ]
            }
        ]
    },
    10: {
        "chapter_name": "Parallelograms and Triangles",
        "theorems": [
            {
                "id": "10.1.1",
                "name": "Opposite Sides Equal",
                "statement": "Parallelogram ki opposite sides equal hoti hain.",
                "proof_steps": [
                    "Maan lo ABCD ek parallelogram hai.",
                    "Diagonal AC draw karo.",
                    "AB || DC aur AD || BC (definition).",
                    "∠BAC = ∠DCA (alternate angles).",
                    "∠BCA = ∠DAC (alternate angles).",
                    "AC common side hai.",
                    "Isliye, ΔABC ≅ ΔCDA (ASA).",
                    "Therefore, AB = CD aur AD = BC (CPCTC)."
                ]
            },
            {
                "id": "10.1.2",
                "name": "Opposite Angles Equal",
                "statement": "Parallelogram ki opposite angles equal hoti hain.",
                "proof_steps": [
                    "Maan lo ABCD parallelogram hai.",
                    "AB || DC aur AD transversal hai.",
                    "∠A + ∠D = 180° (consecutive interior angles).",
                    "AD || BC aur DC transversal hai.",
                    "∠D + ∠C = 180° (consecutive interior angles).",
                    "Isliye, ∠A + ∠D = ∠D + ∠C.",
                    "Therefore, ∠A = ∠C.",
                    "Similarly, ∠B = ∠D."
                ]
            },
            {
                "id": "10.1.3",
                "name": "Diagonals Bisect Each Other",
                "statement": "Parallelogram ke diagonals ek dusre ko bisect karte hain.",
                "proof_steps": [
                    "Maan lo ABCD parallelogram hai, diagonals AC aur BD intersect at O.",
                    "AB || DC aur AC transversal.",
                    "∠OAB = ∠OCD (alternate angles).",
                    "∠OBA = ∠ODC (alternate angles).",
                    "AB = CD (opposite sides of parallelogram).",
                    "Isliye, ΔAOB ≅ ΔCOD (ASA).",
                    "Therefore, AO = OC aur BO = OD (CPCTC)."
                ]
            }
        ]
    },
    11: {
        "chapter_name": "Line and Angle Bisectors",
        "theorems": [
            {
                "id": "11.1.1",
                "name": "Perpendicular Bisector Theorem",
                "statement": "Line segment ke perpendicular bisector par koi bhi point segment ke endpoints se equidistant hota hai.",
                "proof_steps": [
                    "Maan lo AB line segment hai aur PQ uska perpendicular bisector hai.",
                    "M midpoint hai, PM ⊥ AB.",
                    "Maan lo X, PQ par koi point hai.",
                    "ΔXMA aur ΔXMB mein:",
                    "AM = MB (M midpoint hai).",
                    "∠XMA = ∠XMB = 90° (perpendicular).",
                    "XM common side hai.",
                    "Isliye, ΔXMA ≅ ΔXMB (SAS).",
                    "Therefore, XA = XB (CPCTC)."
                ]
            },
            {
                "id": "11.1.2",
                "name": "Angle Bisector Theorem",
                "statement": "Angle ke bisector par koi bhi point angle ki arms se equidistant hota hai.",
                "proof_steps": [
                    "Maan lo ∠AOB hai aur OC uska bisector hai.",
                    "P, OC par koi point hai.",
                    "PM ⊥ OA aur PN ⊥ OB draw karo.",
                    "ΔOPM aur ΔOPN mein:",
                    "∠POM = ∠PON (OC bisector hai).",
                    "∠PMO = ∠PNO = 90°.",
                    "OP common side hai.",
                    "Isliye, ΔOPM ≅ ΔOPN (AAS).",
                    "Therefore, PM = PN (CPCTC)."
                ]
            }
        ]
    },
    12: {
        "chapter_name": "Sides and Angles of Triangle",
        "theorems": [
            {
                "id": "12.1.1",
                "name": "Greater Side Greater Angle",
                "statement": "Triangle mein greater side ke opposite greater angle hota hai.",
                "proof_steps": [
                    "Maan lo ΔABC mein AB > AC.",
                    "AB par point D lo jahan AD = AC.",
                    "CD join karo.",
                    "ΔACD mein, AD = AC, isliye ∠ACD = ∠ADC.",
                    "∠BCD > ∠ACD (part < whole).",
                    "∠BCD > ∠ADC.",
                    "Exterior angle theorem se, ∠ADC > ∠B.",
                    "Isliye, ∠BCD > ∠B.",
                    "Therefore, ∠C > ∠B."
                ]
            },
            {
                "id": "12.1.2",
                "name": "Triangle Inequality",
                "statement": "Triangle ke kisi bhi do sides ka sum third side se greater hota hai.",
                "proof_steps": [
                    "Maan lo ΔABC hai.",
                    "BA ko D tak extend karo jahan AD = AC.",
                    "CD join karo.",
                    "ΔACD mein, AD = AC, isliye ∠ACD = ∠ADC.",
                    "∠BCD > ∠ACD = ∠ADC.",
                    "ΔBCD mein, greater angle ke opposite greater side.",
                    "Isliye, BD > BC.",
                    "BD = BA + AD = BA + AC.",
                    "Therefore, BA + AC > BC."
                ]
            }
        ]
    },
    16: {
        "chapter_name": "Coordinate Geometry",
        "theorems": [
            {
                "id": "16.1.1",
                "name": "Distance Formula",
                "statement": "Do points (x₁,y₁) aur (x₂,y₂) ke beech ki distance: d = √[(x₂-x₁)² + (y₂-y₁)²]",
                "proof_steps": [
                    "Maan lo P(x₁,y₁) aur Q(x₂,y₂) do points hain.",
                    "Right triangle banao horizontal aur vertical lines se.",
                    "Horizontal distance = |x₂ - x₁|.",
                    "Vertical distance = |y₂ - y₁|.",
                    "Pythagoras theorem se:",
                    "d² = (x₂-x₁)² + (y₂-y₁)².",
                    "Therefore, d = √[(x₂-x₁)² + (y₂-y₁)²]."
                ]
            },
            {
                "id": "16.1.2",
                "name": "Midpoint Formula",
                "statement": "Do points (x₁,y₁) aur (x₂,y₂) ka midpoint: M = ((x₁+x₂)/2, (y₁+y₂)/2)",
                "proof_steps": [
                    "Maan lo P(x₁,y₁) aur Q(x₂,y₂) hain.",
                    "Midpoint M(x,y) PQ ko equal parts mein divide karta hai.",
                    "x-coordinate: x₁ se x₂ tak ka average = (x₁+x₂)/2.",
                    "y-coordinate: y₁ se y₂ tak ka average = (y₁+y₂)/2.",
                    "Therefore, M = ((x₁+x₂)/2, (y₁+y₂)/2)."
                ]
            }
        ]
    }
}


# ===========================================
# CLASS 10 THEOREMS (Annexure-D Reduced Syllabus)
# ===========================================
CLASS_10_THEOREMS: dict[int, dict] = {
    24: {
        "chapter_name": "Ratio and Proportion",
        "theorems": [
            {
                "id": "24.1.1",
                "name": "Basic Proportionality Theorem (Thales)",
                "statement": "Triangle mein agar ek line base ke parallel ho aur do sides ko cut kare, toh sides ko same ratio mein divide karti hai.",
                "proof_steps": [
                    "Maan lo ΔABC hai aur DE || BC, jahan D, AB par aur E, AC par hai.",
                    "BE aur CD join karo.",
                    "ΔBDE aur ΔCDE ka area equal hai (same base DE, same height).",
                    "ar(ΔADE)/ar(ΔBDE) = AD/DB (same height).",
                    "ar(ΔADE)/ar(ΔCDE) = AE/EC (same height).",
                    "Isliye, AD/DB = AE/EC.",
                    "Therefore, sides same ratio mein divide hui."
                ]
            }
        ]
    },
    25: {
        "chapter_name": "Chords of Circle",
        "theorems": [
            {
                "id": "25.1.1",
                "name": "Perpendicular from Center to Chord",
                "statement": "Circle ke center se chord par perpendicular chord ko bisect karta hai.",
                "proof_steps": [
                    "Maan lo circle ka center O hai aur chord AB hai.",
                    "OM ⊥ AB draw karo.",
                    "ΔOMA aur ΔOMB mein:",
                    "OA = OB (radii of same circle).",
                    "OM common side hai.",
                    "∠OMA = ∠OMB = 90°.",
                    "Isliye, ΔOMA ≅ ΔOMB (RHS).",
                    "Therefore, AM = MB (CPCTC)."
                ]
            },
            {
                "id": "25.1.2",
                "name": "Equal Chords Equidistant from Center",
                "statement": "Equal chords circle ke center se equidistant hote hain.",
                "proof_steps": [
                    "Maan lo AB aur CD equal chords hain.",
                    "OM ⊥ AB aur ON ⊥ CD.",
                    "AM = AB/2 aur CN = CD/2 (perpendicular bisects).",
                    "AB = CD, isliye AM = CN.",
                    "ΔOMA aur ΔONC mein:",
                    "OA = OC (radii).",
                    "AM = CN.",
                    "Isliye, ΔOMA ≅ ΔONC (RHS).",
                    "Therefore, OM = ON."
                ]
            }
        ]
    },
    26: {
        "chapter_name": "Tangents to Circle",
        "theorems": [
            {
                "id": "26.1.1",
                "name": "Tangent Perpendicular to Radius",
                "statement": "Circle ka tangent point of contact par radius ke perpendicular hota hai.",
                "proof_steps": [
                    "Maan lo circle ka center O hai aur tangent AB point P par hai.",
                    "Maan lo OP ⊥ AB nahi hai.",
                    "O se AB par perpendicular OQ draw karo.",
                    "Q se R lo jahan PQ = QR.",
                    "ΔOPQ ≅ ΔORQ (SAS).",
                    "Isliye, OR = OP = radius.",
                    "Par R circle ke bahar hona chahiye (tangent property).",
                    "Contradiction! Isliye, OP ⊥ AB."
                ]
            },
            {
                "id": "26.1.2",
                "name": "Tangents from External Point Equal",
                "statement": "Circle ke bahar ke point se draw kiye gaye tangents equal hote hain.",
                "proof_steps": [
                    "Maan lo P external point hai, PA aur PB tangents hain.",
                    "OA aur OB join karo (O center hai).",
                    "ΔOAP aur ΔOBP mein:",
                    "OA = OB (radii).",
                    "OP common side.",
                    "∠OAP = ∠OBP = 90° (tangent ⊥ radius).",
                    "Isliye, ΔOAP ≅ ΔOBP (RHS).",
                    "Therefore, PA = PB (CPCTC)."
                ]
            }
        ]
    },
    30: {
        "chapter_name": "Trigonometry",
        "theorems": [
            {
                "id": "30.1.1",
                "name": "Pythagorean Identity",
                "statement": "sin²θ + cos²θ = 1",
                "proof_steps": [
                    "Maan lo right triangle ABC hai, ∠B = 90°.",
                    "sinθ = opposite/hypotenuse = AC/AB.",
                    "cosθ = adjacent/hypotenuse = BC/AB.",
                    "sin²θ + cos²θ = (AC/AB)² + (BC/AB)².",
                    "= (AC² + BC²) / AB².",
                    "Pythagoras se, AC² + BC² = AB².",
                    "= AB² / AB² = 1.",
                    "Therefore, sin²θ + cos²θ = 1."
                ]
            },
            {
                "id": "30.1.2",
                "name": "tan θ = sin θ / cos θ",
                "statement": "Tangent, sine aur cosine ka ratio hai.",
                "proof_steps": [
                    "Maan lo right triangle ABC hai, ∠B = 90°.",
                    "sinθ = AC/AB (opposite/hypotenuse).",
                    "cosθ = BC/AB (adjacent/hypotenuse).",
                    "tanθ = AC/BC (opposite/adjacent).",
                    "sinθ/cosθ = (AC/AB) / (BC/AB).",
                    "= (AC/AB) × (AB/BC).",
                    "= AC/BC = tanθ.",
                    "Therefore, tanθ = sinθ/cosθ."
                ]
            }
        ]
    }
}


# ===========================================
# HELPER FUNCTIONS
# ===========================================

VALID_CLASS_LEVELS = ["9", "10", None]

VALID_CHAPTERS_CLASS_9 = [9, 10, 11, 12, 16]
VALID_CHAPTERS_CLASS_10 = [24, 25, 26, 30]


def _validate_class_level(class_level: str | None) -> str | None:
    """Validate class_level parameter."""
    if class_level is None:
        return None
    if class_level not in ["9", "10"]:
        raise ValidationError(
            f"Invalid class_level '{class_level}'. Valid values: '9', '10', ya None."
        )
    return class_level


def _validate_chapter(chapter: int, class_level: str | None) -> int:
    """Validate chapter number based on class level."""
    if chapter is None:
        raise ValidationError("Chapter number required hai.")
    
    if not isinstance(chapter, int) or chapter <= 0:
        raise ValidationError(f"Chapter '{chapter}' valid nahi hai. Positive integer do.")
    
    if class_level == "9":
        if chapter not in VALID_CHAPTERS_CLASS_9:
            raise ValidationError(
                f"Chapter {chapter} Class 9 ke syllabus mein nahi hai. Valid chapters: {VALID_CHAPTERS_CLASS_9}"
            )
    elif class_level == "10":
        if chapter not in VALID_CHAPTERS_CLASS_10:
            raise ValidationError(
                f"Chapter {chapter} Class 10 ke syllabus mein nahi hai. Valid chapters: {VALID_CHAPTERS_CLASS_10}"
            )
    else:
        # Check if chapter exists in either class
        all_chapters = VALID_CHAPTERS_CLASS_9 + VALID_CHAPTERS_CLASS_10
        if chapter not in all_chapters:
            raise ValidationError(
                f"Chapter {chapter} syllabus mein nahi hai. Valid chapters: {all_chapters}"
            )
    
    return chapter


def _get_chapter_data(chapter: int, class_level: str | None) -> dict | None:
    """Get chapter data filtered by class level."""
    if class_level == "9":
        return CLASS_9_THEOREMS.get(chapter)
    elif class_level == "10":
        return CLASS_10_THEOREMS.get(chapter)
    else:
        # Check both
        data = CLASS_9_THEOREMS.get(chapter) or CLASS_10_THEOREMS.get(chapter)
        return data


def _get_class_from_chapter(chapter: int) -> str:
    """Determine class level from chapter number."""
    if chapter in VALID_CHAPTERS_CLASS_9:
        return "9"
    elif chapter in VALID_CHAPTERS_CLASS_10:
        return "10"
    return "Unknown"


# ===========================================
# MCP TOOLS
# ===========================================

@tool()
@handle_math_error
def get_theorem(
    chapter: int,
    theorem_name_or_number: str | None = None,
    class_level: str | None = None
) -> str:
    """
    Get theorem statement and proof for BSEK Class 9 or 10.
    
    Args:
        chapter: Chapter number (9, 10, 11, 12, 16 for Class 9; 24, 25, 26, 30 for Class 10).
        theorem_name_or_number: Optional theorem name or ID (e.g., "SAS", "9.1.1"). If None, lists all theorems.
        class_level: Filter by class - "9", "10", or None for all.
        
    Returns:
        Theorem statement and proof steps.
    """
    try:
        # Validate class_level
        class_level = _validate_class_level(class_level)
        
        # Validate chapter
        chapter = _validate_chapter(chapter, class_level)
        
        # Get chapter data
        chapter_data = _get_chapter_data(chapter, class_level)
        
        if chapter_data is None:
            return f"Error: Chapter {chapter} ke theorems available nahi hain."
        
        # Determine actual class for display
        actual_class = _get_class_from_chapter(chapter)
        
        # If no specific theorem requested, list all
        if theorem_name_or_number is None:
            theorems = chapter_data.get("theorems", [])
            if not theorems:
                return f"Error: Chapter {chapter} ({chapter_data['chapter_name']}) mein koi theorems nahi hain."
            
            theorem_list = "\n".join(f"  - {t['id']}: {t['name']}" for t in theorems)
            return (
                f"**Chapter {chapter} (Class {actual_class}): {chapter_data['chapter_name']}**\n\n"
                f"**Theorems**:\n{theorem_list}\n\n"
                f"_Use get_theorem({chapter}, 'theorem_name') for specific theorem._"
            )
        
        # Find specific theorem
        theorems = chapter_data.get("theorems", [])
        search_term = theorem_name_or_number.lower().strip()
        
        found_theorem = None
        for t in theorems:
            if t["id"] == search_term or t["name"].lower() == search_term or search_term in t["name"].lower():
                found_theorem = t
                break
        
        if found_theorem is None:
            available = ", ".join(t["name"] for t in theorems)
            return (
                f"Error: Theorem '{theorem_name_or_number}' chapter {chapter} mein nahi mila.\n\n"
                f"Available theorems: {available}"
            )
        
        # Format theorem output
        proof_steps = "\n".join(f"  **Step {i+1}**: {step}" for i, step in enumerate(found_theorem["proof_steps"]))
        
        return f"""**Theorem {found_theorem['id']}** (Class {actual_class}): {found_theorem['name']}

**Chapter {chapter}**: {chapter_data['chapter_name']}

**Statement**: 
{found_theorem['statement']}

**Proof Steps**:
{proof_steps}"""

    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: Theorem fetch karne mein problem hui. Check karo inputs."
