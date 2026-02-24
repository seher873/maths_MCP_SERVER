"""
Exercises Tool - Exercise explanations and practice questions for BSEK Class 9 & 10.
"""

from typing import Optional
import sympy as sp
import random

try:
    from ..main import mcp
    from ..utils.helpers import format_result
    from ..utils.exceptions import handle_math_error, ValidationError
    MCP_AVAILABLE = True
except ImportError:
    mcp = None
    MCP_AVAILABLE = False
    def handle_math_error(func):
        return func
    class ValidationError(Exception):
        pass
    def format_result(x):
        return str(x)

# Create dummy decorator if mcp is None
def _tool():
    if MCP_AVAILABLE:
        return mcp.tool()
    def decorator(func):
        return func
    return decorator


# ===========================================
# CLASS 9 EXERCISES (Annexure-C Reduced Syllabus)
# ===========================================
CLASS_9_EXERCISES: dict[str, dict] = {
    "9.1": {
        "chapter": 9,
        "chapter_name": "Congruent Triangles",
        "description": "Congruent triangles ki identification aur SAS, ASA postulates apply karna.",
        "sample_questions": [
            {
                "question": "ΔABC aur ΔDEF mein, AB = DE, ∠B = ∠E, aur BC = EF. Kaunsa congruence rule apply hota hai?",
                "hint": "Do sides aur included angle equal hain.",
                "solution": "SAS (Side-Angle-Side) congruence rule apply hota hai. Isliye, ΔABC ≅ ΔDEF."
            },
            {
                "question": "Agar ΔPQR ≅ ΔXYZ, toh corresponding equal parts list karo.",
                "hint": "CPCTC use karo - Corresponding Parts of Congruent Triangles are Congruent.",
                "solution": "PQ = XY, QR = YZ, PR = XZ, ∠P = ∠X, ∠Q = ∠Y, ∠R = ∠Z"
            }
        ]
    },
    "9.2": {
        "chapter": 9,
        "chapter_name": "Congruent Triangles",
        "description": "SSS aur RHS congruence rules apply karna.",
        "sample_questions": [
            {
                "question": "Do right triangles mein hypotenuse aur ek side equal hai. Kaunsa rule apply hoga?",
                "hint": "Right triangle, hypotenuse aur side...",
                "solution": "RHS (Right angle-Hypotenuse-Side) rule apply hoga."
            }
        ]
    },
    "10.1": {
        "chapter": 10,
        "chapter_name": "Parallelograms and Triangles",
        "description": "Parallelogram ke properties prove karna aur apply karna.",
        "sample_questions": [
            {
                "question": "ABCD parallelogram mein, agar AB = 8cm aur BC = 5cm, toh perimeter find karo.",
                "hint": "Opposite sides equal hoti hain.",
                "solution": "AB = CD = 8cm, BC = AD = 5cm. Perimeter = 2(8 + 5) = 2 × 13 = 26cm"
            },
            {
                "question": "Parallelogram ke adjacent angles ka sum kya hota hai?",
                "hint": "Consecutive interior angles...",
                "solution": "Adjacent angles supplementary hote hain, sum = 180°"
            }
        ]
    },
    "10.2": {
        "chapter": 10,
        "chapter_name": "Parallelograms and Triangles",
        "description": "Diagonals ke properties aur mid-point theorem.",
        "sample_questions": [
            {
                "question": "Parallelogram ke diagonals kaise hote hain?",
                "hint": "Intersection point par...",
                "solution": "Diagonals ek dusre ko bisect karte hain."
            }
        ]
    },
    "11.2": {
        "chapter": 11,
        "chapter_name": "Line and Angle Bisectors",
        "description": "Perpendicular bisector ke properties.",
        "sample_questions": [
            {
                "question": "Line segment AB ka perpendicular bisector PQ hai. Agar X, PQ par koi point hai aur XA = 7cm, toh XB = ?",
                "hint": "Perpendicular bisector theorem...",
                "solution": "XA = XB (theorem se). Isliye, XB = 7cm"
            }
        ]
    },
    "11.3": {
        "chapter": 11,
        "chapter_name": "Line and Angle Bisectors",
        "description": "Angle bisector ke properties.",
        "sample_questions": [
            {
                "question": "∠ABC = 60° aur BD uska bisector hai. ∠ABD = ?",
                "hint": "Bisector angle ko equal parts mein divide karta hai.",
                "solution": "∠ABD = ∠ABC / 2 = 60° / 2 = 30°"
            }
        ]
    },
    "12.1": {
        "chapter": 12,
        "chapter_name": "Sides and Angles of Triangle",
        "description": "Triangle inequalities prove aur apply karna.",
        "sample_questions": [
            {
                "question": "ΔABC mein AB = 5cm, BC = 7cm. AC ki possible length kya ho sakti hai?",
                "hint": "Triangle inequality theorem use karo.",
                "solution": "AC < AB + BC = 12cm aur AC > |BC - AB| = 2cm. Isliye, 2cm < AC < 12cm"
            }
        ]
    },
    "13.1": {
        "chapter": 13,
        "chapter_name": "Practical Geometry - Triangles",
        "description": "Triangle constructions using compass and ruler.",
        "sample_questions": [
            {
                "question": "3 sides given hone par triangle kaise construct karte hain?",
                "hint": "SSS construction...",
                "solution": "1) Base draw karo. 2) Arcs draw karo remaining sides se. 3) Intersection point se complete karo."
            }
        ]
    },
    "16.2": {
        "chapter": 16,
        "chapter_name": "Coordinate Geometry",
        "description": "Distance formula apply karna.",
        "sample_questions": [
            {
                "question": "Points A(2, 3) aur B(5, 7) ke beech ki distance find karo.",
                "hint": "Distance formula use karo.",
                "solution": "d = √[(5-2)² + (7-3)²] = √[9 + 16] = √25 = 5 units"
            }
        ]
    },
    "16.3": {
        "chapter": 16,
        "chapter_name": "Coordinate Geometry",
        "description": "Midpoint aur collinearity check karna.",
        "sample_questions": [
            {
                "question": "Points A(1, 2) aur B(5, 6) ka midpoint find karo.",
                "hint": "Midpoint formula: ((x₁+x₂)/2, (y₁+y₂)/2)",
                "solution": "M = ((1+5)/2, (2+6)/2) = (3, 4)"
            }
        ]
    }
}


# ===========================================
# CLASS 10 EXERCISES (Annexure-D Reduced Syllabus)
# ===========================================
CLASS_10_EXERCISES: dict[str, dict] = {
    "24.2": {
        "chapter": 24,
        "chapter_name": "Ratio and Proportion",
        "description": "Proportion theorems apply karna aur problems solve karna.",
        "sample_questions": [
            {
                "question": "Agar a:b = 3:4 aur b:c = 8:9, toh a:b:c find karo.",
                "hint": "b ko equal karo LCM se.",
                "solution": "b ka LCM = 8. a:b = 6:8, b:c = 8:9. Isliye, a:b:c = 6:8:9"
            },
            {
                "question": "Agar 3x = 5y, toh x:y = ?",
                "hint": "Cross multiply karo.",
                "solution": "3x = 5y → x/y = 5/3 → x:y = 5:3"
            }
        ]
    },
    "25.3": {
        "chapter": 25,
        "chapter_name": "Chords of Circle",
        "description": "Chord properties aur calculations.",
        "sample_questions": [
            {
                "question": "Circle ka radius 5cm hai. Center se chord ki distance 3cm hai. Chord ki length find karo.",
                "hint": "Pythagoras theorem use karo.",
                "solution": "Half chord = √(5² - 3²) = √(25-9) = √16 = 4cm. Full chord = 8cm"
            }
        ]
    },
    "26.2": {
        "chapter": 26,
        "chapter_name": "Tangents to Circle",
        "description": "Tangent properties prove aur apply karna.",
        "sample_questions": [
            {
                "question": "Circle ke bahar point P se tangent ki length 12cm hai. Point ki center se distance 13cm hai. Radius find karo.",
                "hint": "Tangent ⊥ radius, Pythagoras use karo.",
                "solution": "r² + 12² = 13² → r² = 169 - 144 = 25 → r = 5cm"
            }
        ]
    },
    "26.3": {
        "chapter": 26,
        "chapter_name": "Tangents to Circle",
        "description": "Tangents from external point.",
        "sample_questions": [
            {
                "question": "External point se do tangents draw kiye. Ek tangent ki length 8cm hai. Dusre tangent ki length = ?",
                "hint": "Tangents from external point are equal.",
                "solution": "Dono tangents equal hote hain. Isliye, dusra tangent = 8cm"
            }
        ]
    },
    "30.3": {
        "chapter": 30,
        "chapter_name": "Trigonometry",
        "description": "Trigonometric ratios calculate karna.",
        "sample_questions": [
            {
                "question": "Right triangle mein opposite = 3, adjacent = 4, hypotenuse = 5. sinθ, cosθ, tanθ find karo.",
                "hint": "Ratios use karo.",
                "solution": "sinθ = 3/5, cosθ = 4/5, tanθ = 3/4"
            }
        ]
    },
    "30.4": {
        "chapter": 30,
        "chapter_name": "Trigonometry",
        "description": "Trigonometric identities verify karna.",
        "sample_questions": [
            {
                "question": "Prove karo: sin²30° + cos²30° = 1",
                "hint": "Values substitute karo.",
                "solution": "sin30° = 1/2, cos30° = √3/2. (1/2)² + (√3/2)² = 1/4 + 3/4 = 1"
            }
        ]
    },
    "30.5": {
        "chapter": 30,
        "chapter_name": "Trigonometry",
        "description": "Angle of elevation and depression problems.",
        "sample_questions": [
            {
                "question": "Tower ke top se angle of elevation 30° hai. Tower se 30m door se. Tower ki height find karo.",
                "hint": "tan30° = height/distance.",
                "solution": "tan30° = h/30 → 1/√3 = h/30 → h = 30/√3 = 10√3 ≈ 17.32m"
            }
        ]
    }
}


# ===========================================
# HELPER FUNCTIONS
# ===========================================

VALID_CLASS_LEVELS = ["9", "10", None]
VALID_CHAPTERS_CLASS_9 = [9, 10, 11, 12, 13, 16]
VALID_CHAPTERS_CLASS_10 = [24, 25, 26, 30]


def _validate_class_level(class_level: Optional[str]) -> Optional[str]:
    """Validate class_level parameter."""
    if class_level is None:
        return None
    if class_level not in ["9", "10"]:
        raise ValidationError(f"Invalid class_level '{class_level}'. Valid values: '9', '10', ya None.")
    return class_level


def _validate_chapter(chapter: int, class_level: Optional[str]) -> int:
    """Validate chapter number based on class level."""
    if chapter is None:
        raise ValidationError("Chapter number required hai.")
    if not isinstance(chapter, int) or chapter <= 0:
        raise ValidationError(f"Chapter '{chapter}' valid nahi hai. Positive integer do.")
    if class_level == "9":
        if chapter not in VALID_CHAPTERS_CLASS_9:
            raise ValidationError(f"Chapter {chapter} Class 9 ke syllabus mein nahi hai. Valid chapters: {VALID_CHAPTERS_CLASS_9}")
    elif class_level == "10":
        if chapter not in VALID_CHAPTERS_CLASS_10:
            raise ValidationError(f"Chapter {chapter} Class 10 ke syllabus mein nahi hai. Valid chapters: {VALID_CHAPTERS_CLASS_10}")
    else:
        all_chapters = VALID_CHAPTERS_CLASS_9 + VALID_CHAPTERS_CLASS_10
        if chapter not in all_chapters:
            raise ValidationError(f"Chapter {chapter} syllabus mein nahi hai. Valid chapters: {all_chapters}")
    return chapter


def _get_exercise_data(exercise_key: str, class_level: str | None) -> dict | None:
    """Get exercise data filtered by class level."""
    if class_level == "9":
        return CLASS_9_EXERCISES.get(exercise_key)
    elif class_level == "10":
        return CLASS_10_EXERCISES.get(exercise_key)
    else:
        return CLASS_9_EXERCISES.get(exercise_key) or CLASS_10_EXERCISES.get(exercise_key)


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

@_tool()
@handle_math_error
def explain_exercise(chapter: int, exercise_num: str, class_level: Optional[str] = None) -> str:
    """Get explanation and sample questions for a specific exercise."""
    try:
        class_level = _validate_class_level(class_level)
        chapter = _validate_chapter(chapter, class_level)
        
        if not exercise_num or not exercise_num.strip():
            return "Error: Exercise number required hai (e.g., '9.1', '10.2')."
        
        exercise_key = exercise_num.strip()
        actual_class = _get_class_from_chapter(chapter)
        exercise_data = _get_exercise_data(exercise_key, class_level)
        
        if exercise_data is None:
            if class_level == "9":
                valid = list(CLASS_9_EXERCISES.keys())
            elif class_level == "10":
                valid = list(CLASS_10_EXERCISES.keys())
            else:
                valid = list(CLASS_9_EXERCISES.keys()) + list(CLASS_10_EXERCISES.keys())
            return f"Error: Exercise {exercise_key} available nahi hai. Valid exercises: {valid}"
        
        output = f"**Exercise {exercise_key}** (Class {actual_class})\n\n"
        output += f"**Chapter {chapter}: {exercise_data['chapter_name']}**\n\n"
        output += f"**Description**: {exercise_data['description']}\n\n"
        
        questions = exercise_data.get("sample_questions", [])
        if not questions:
            output += "_No sample questions available._"
        else:
            output += "**Sample Question & Solution**:\n\n"
            for i, q in enumerate(questions[:2], 1):
                output += f"**Q{i}**: {q['question']}\n\n"
                output += f"_Hint_: {q.get('hint', 'Think about the concept.')}\n\n"
                output += f"**Solution**: {q['solution']}\n\n"
        
        return output.strip()
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: Exercise explain karne mein problem hui. Check karo inputs."


@_tool()
@handle_math_error
def generate_practice_question(chapter: int, class_level: Optional[str] = None, num: int = 1) -> str:
    """Generate random practice questions for the given chapter."""
    try:
        class_level = _validate_class_level(class_level)
        chapter = _validate_chapter(chapter, class_level)
        
        if num < 1 or num > 10:
            return "Error: num questions 1 se 10 ke beech hona chahiye."
        
        actual_class = _get_class_from_chapter(chapter)
        
        if class_level == "9":
            exercises = {k: v for k, v in CLASS_9_EXERCISES.items() if v['chapter'] == chapter}
        elif class_level == "10":
            exercises = {k: v for k, v in CLASS_10_EXERCISES.items() if v['chapter'] == chapter}
        else:
            exercises = {k: v for k, v in {**CLASS_9_EXERCISES, **CLASS_10_EXERCISES}.items() if v['chapter'] == chapter}
        
        if not exercises:
            return f"Error: Chapter {chapter} ke liye practice questions available nahi hain."
        
        output = f"**Practice Questions - Chapter {chapter}** (Class {actual_class})\n\n"
        
        for q_num in range(num):
            exercise_key = random.choice(list(exercises.keys()))
            exercise_data = exercises[exercise_key]
            questions = exercise_data.get("sample_questions", [])
            
            if not questions:
                continue
            
            base_q = random.choice(questions)
            
            # Dynamic variations
            if chapter == 16:
                x1, y1 = random.randint(-10, 10), random.randint(-10, 10)
                x2, y2 = random.randint(-10, 10), random.randint(-10, 10)
                dx, dy = x2 - x1, y2 - y1
                distance_sq = dx**2 + dy**2
                distance = sp.sqrt(distance_sq)
                question = f"Points A({x1}, {y1}) aur B({x2}, {y2}) ke beech ki distance find karo."
                hint = "Distance formula: d = √[(x₂-x₁)² + (y₂-y₁)²]"
                solution = f"d = √[({dx})² + ({dy})²] = √{distance_sq} = {format_result(distance)}"
            elif chapter == 12:
                a = random.randint(3, 8)
                b = random.randint(4, 10)
                min_val = abs(b - a)
                max_val = a + b
                question = f"ΔABC mein AB = {a}cm, BC = {b}cm. AC ki possible range kya hogi?"
                hint = "Triangle inequality: |a-b| < c < a+b"
                solution = f"{min_val}cm < AC < {max_val}cm"
            elif chapter == 30:
                opp = random.choice([3, 4, 5, 6, 8])
                adj = random.choice([3, 4, 5, 6, 8])
                hyp = sp.sqrt(opp**2 + adj**2)
                question = f"Right triangle mein opposite = {opp}, adjacent = {adj}. sinθ, cosθ, tanθ find karo."
                hint = "sin = opp/hyp, cos = adj/hyp, tan = opp/adj"
                solution = f"hypotenuse = {format_result(hyp)}\n\nsinθ = {opp}/{format_result(hyp)}, cosθ = {adj}/{format_result(hyp)}, tanθ = {opp}/{adj}"
            elif chapter == 25:
                radius = random.choice([5, 10, 13, 15])
                distance = random.randint(3, min(radius - 2, 12))
                half_chord = sp.sqrt(radius**2 - distance**2)
                question = f"Circle ka radius {radius}cm hai. Center se chord ki distance {distance}cm hai. Chord ki length find karo."
                hint = "Pythagoras: (half_chord)² = r² - d²"
                solution = f"Half chord = √({radius}² - {distance}²) = {format_result(half_chord)}cm\n\nFull chord = {format_result(2 * half_chord)}cm"
            else:
                question = base_q['question']
                hint = base_q.get('hint', 'Chapter concepts apply karo.')
                solution = base_q['solution']
            
            output += f"**Q{q_num + 1}**: {question}\n\n"
            output += f"_Hint_: {hint}\n\n"
            output += f"**Answer**: {solution}\n\n"
            output += "---\n\n"
        
        return output.strip()
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: Practice question generate karne mein problem hui."
