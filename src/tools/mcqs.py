"""
MCQs Tool - Multiple Choice Questions for BSEK Class 9 & 10.
"""

from typing import Optional
import random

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
# CLASS 9 MCQ BANK (Annexure-C Reduced Syllabus)
# ===========================================
CLASS_9_MCQS: dict[int, list[dict]] = {
    9: [  # Congruent Triangles
        {
            "question": "Which theorem proves two triangles congruent if two sides and included angle are equal?",
            "options": ["ASA", "SAS", "SSS", "RHS"],
            "answer": "SAS",
            "explanation": "SAS (Side-Angle-Side) congruence rule states that if two sides and the included angle of one triangle are equal to two sides and included angle of another triangle, the triangles are congruent."
        },
        {
            "question": "In ΔABC ≅ ΔDEF, if AB = 5cm, then DE = ?",
            "options": ["4cm", "5cm", "6cm", "Cannot say"],
            "answer": "5cm",
            "explanation": "Corresponding parts of congruent triangles are equal (CPCTC). Since AB corresponds to DE, DE = AB = 5cm."
        },
        {
            "question": "Two right triangles are congruent if hypotenuse and one side are equal. This is:",
            "options": ["SAS", "ASA", "SSS", "RHS"],
            "answer": "RHS",
            "explanation": "RHS (Right angle-Hypotenuse-Side) is the congruence rule specifically for right triangles."
        },
        {
            "question": "If three sides of one triangle are equal to three sides of another triangle, the congruence rule is:",
            "options": ["SAS", "ASA", "SSS", "AAS"],
            "answer": "SSS",
            "explanation": "SSS (Side-Side-Side) congruence rule states that if all three sides of one triangle are equal to three sides of another triangle, the triangles are congruent."
        },
        {
            "question": "In congruent triangles, corresponding angles are:",
            "options": ["Equal", "Supplementary", "Complementary", "Different"],
            "answer": "Equal",
            "explanation": "By CPCTC (Corresponding Parts of Congruent Triangles are Congruent), all corresponding angles and sides are equal."
        }
    ],
    10: [  # Parallelograms
        {
            "question": "The opposite sides of a parallelogram are:",
            "options": ["Equal", "Unequal", "Perpendicular", "None of these"],
            "answer": "Equal",
            "explanation": "One of the fundamental properties of a parallelogram is that opposite sides are equal in length."
        },
        {
            "question": "The sum of adjacent angles in a parallelogram is:",
            "options": ["90°", "180°", "270°", "360°"],
            "answer": "180°",
            "explanation": "Adjacent angles in a parallelogram are supplementary (sum = 180°) because they are consecutive interior angles."
        },
        {
            "question": "The diagonals of a parallelogram:",
            "options": ["Are equal", "Bisect each other", "Are perpendicular", "None of these"],
            "answer": "Bisect each other",
            "explanation": "The diagonals of a parallelogram bisect each other, meaning they cut each other into two equal parts."
        },
        {
            "question": "If one angle of a parallelogram is 90°, it is a:",
            "options": ["Rhombus", "Rectangle", "Square", "Trapezium"],
            "answer": "Rectangle",
            "explanation": "If one angle of a parallelogram is 90°, all angles are 90° (opposite angles equal, adjacent supplementary), making it a rectangle."
        }
    ],
    11: [  # Line and Angle Bisectors
        {
            "question": "Any point on the perpendicular bisector of a line segment is:",
            "options": [
                "Equidistant from the endpoints",
                "Closer to one endpoint",
                "On the segment",
                "None of these"
            ],
            "answer": "Equidistant from the endpoints",
            "explanation": "The perpendicular bisector theorem states that any point on the perpendicular bisector is equidistant from both endpoints of the segment."
        },
        {
            "question": "Any point on the angle bisector is equidistant from:",
            "options": [
                "The vertices",
                "The arms of the angle",
                "The opposite side",
                "None of these"
            ],
            "answer": "The arms of the angle",
            "explanation": "The angle bisector theorem states that any point on the angle bisector is equidistant from both arms of the angle."
        },
        {
            "question": "The bisector of an angle divides it into:",
            "options": [
                "Two supplementary angles",
                "Two complementary angles",
                "Two equal angles",
                "Two unequal angles"
            ],
            "answer": "Two equal angles",
            "explanation": "By definition, an angle bisector divides an angle into two equal (congruent) angles."
        }
    ],
    12: [  # Sides and Angles of Triangle
        {
            "question": "In a triangle, the greater side has the ______ angle opposite to it.",
            "options": ["Smaller", "Greater", "Right", "Acute"],
            "answer": "Greater",
            "explanation": "The greater side theorem states that in a triangle, the angle opposite to the greater side is greater."
        },
        {
            "question": "The sum of any two sides of a triangle is always ______ than the third side.",
            "options": ["Less", "Equal", "Greater", "Half"],
            "answer": "Greater",
            "explanation": "Triangle inequality theorem: The sum of any two sides of a triangle is always greater than the third side."
        },
        {
            "question": "In ΔABC, if AB = 5cm and BC = 8cm, then AC can be:",
            "options": ["2cm", "3cm", "10cm", "15cm"],
            "answer": "10cm",
            "explanation": "By triangle inequality: |8-5| < AC < 8+5, so 3 < AC < 13. Only 10cm satisfies this condition."
        },
        {
            "question": "The difference of any two sides of a triangle is always ______ than the third side.",
            "options": ["Greater", "Less", "Equal", "Double"],
            "answer": "Less",
            "explanation": "Triangle inequality corollary: The difference of any two sides is always less than the third side."
        }
    ],
    16: [  # Coordinate Geometry
        {
            "question": "The distance between points (0, 0) and (3, 4) is:",
            "options": ["5 units", "7 units", "12 units", "25 units"],
            "answer": "5 units",
            "explanation": "Using distance formula: d = √[(3-0)² + (4-0)²] = √(9+16) = √25 = 5 units."
        },
        {
            "question": "The midpoint of (2, 4) and (6, 8) is:",
            "options": ["(4, 6)", "(8, 12)", "(2, 4)", "(3, 6)"],
            "answer": "(4, 6)",
            "explanation": "Midpoint formula: M = ((2+6)/2, (4+8)/2) = (8/2, 12/2) = (4, 6)."
        },
        {
            "question": "Three points are collinear if:",
            "options": [
                "They form a triangle",
                "They lie on the same line",
                "They are equidistant",
                "None of these"
            ],
            "answer": "They lie on the same line",
            "explanation": "Collinear points are points that lie on the same straight line."
        },
        {
            "question": "The distance formula is derived from:",
            "options": [
                "Area formula",
                "Pythagoras theorem",
                "Midpoint formula",
                "Slope formula"
            ],
            "answer": "Pythagoras theorem",
            "explanation": "The distance formula is essentially the Pythagorean theorem applied to coordinate geometry."
        }
    ]
}


# ===========================================
# CLASS 10 MCQ BANK (Annexure-D Reduced Syllabus)
# ===========================================
CLASS_10_MCQS: dict[int, list[dict]] = {
    24: [  # Ratio and Proportion
        {
            "question": "If a:b = 2:3 and b:c = 4:5, then a:b:c = ?",
            "options": ["2:3:5", "8:12:15", "2:4:5", "6:9:15"],
            "answer": "8:12:15",
            "explanation": "Make b equal in both ratios. LCM of 3 and 4 is 12. a:b = 8:12, b:c = 12:15. Therefore, a:b:c = 8:12:15."
        },
        {
            "question": "If 5x = 7y, then x:y = ?",
            "options": ["5:7", "7:5", "12:5", "7:12"],
            "answer": "7:5",
            "explanation": "5x = 7y → x/y = 7/5 → x:y = 7:5"
        },
        {
            "question": "The ratio 3:4 expressed as a percentage is:",
            "options": ["30%", "40%", "75%", "133%"],
            "answer": "75%",
            "explanation": "3:4 = 3/4 = 0.75 = 75%"
        },
        {
            "question": "If a/b = c/d, then this proportion is written as:",
            "options": [
                "a:b::c:d",
                "a:c::b:d",
                "a:d::b:c",
                "None of these"
            ],
            "answer": "a:b::c:d",
            "explanation": "The proportion a/b = c/d is written as a:b::c:d (read as 'a is to b as c is to d')."
        }
    ],
    25: [  # Chords of Circle
        {
            "question": "The perpendicular from the center of a circle to a chord ______ the chord.",
            "options": ["Bisects", "Trisects", "Doubles", "Halves"],
            "answer": "Bisects",
            "explanation": "Theorem: The perpendicular drawn from the center of a circle to a chord bisects the chord."
        },
        {
            "question": "Equal chords of a circle are ______ from the center.",
            "options": [
                "Equidistant",
                "At different distances",
                "Perpendicular",
                "Parallel"
            ],
            "answer": "Equidistant",
            "explanation": "Theorem: Equal chords of a circle are equidistant from the center."
        },
        {
            "question": "A chord of length 8cm is at a distance of 3cm from the center. The radius is:",
            "options": ["4cm", "5cm", "6cm", "7cm"],
            "answer": "5cm",
            "explanation": "Half chord = 4cm, distance = 3cm. Using Pythagoras: r² = 4² + 3² = 16 + 9 = 25. So r = 5cm."
        },
        {
            "question": "The longest chord of a circle is called:",
            "options": ["Radius", "Arc", "Diameter", "Tangent"],
            "answer": "Diameter",
            "explanation": "Diameter is the longest chord of a circle, passing through the center."
        }
    ],
    26: [  # Tangents
        {
            "question": "A tangent to a circle is ______ to the radius at the point of contact.",
            "options": ["Parallel", "Perpendicular", "Equal", "Inclined at 45°"],
            "answer": "Perpendicular",
            "explanation": "Theorem: The tangent at any point of a circle is perpendicular to the radius through the point of contact."
        },
        {
            "question": "The number of tangents that can be drawn from an external point to a circle is:",
            "options": ["1", "2", "3", "Infinite"],
            "answer": "2",
            "explanation": "From any external point, exactly two tangents can be drawn to a circle, and they are equal in length."
        },
        {
            "question": "Tangents drawn from an external point to a circle are:",
            "options": ["Unequal", "Equal", "Perpendicular", "Parallel"],
            "answer": "Equal",
            "explanation": "Theorem: The lengths of tangents drawn from an external point to a circle are equal."
        },
        {
            "question": "If a tangent from point P to a circle is 12cm and distance from P to center is 13cm, the radius is:",
            "options": ["5cm", "6cm", "7cm", "8cm"],
            "answer": "5cm",
            "explanation": "Using Pythagoras: r² + 12² = 13² → r² = 169 - 144 = 25 → r = 5cm"
        }
    ],
    30: [  # Trigonometry
        {
            "question": "The value of sin²30° + cos²30° is:",
            "options": ["0", "1/2", "1", "2"],
            "answer": "1",
            "explanation": "By Pythagorean identity: sin²θ + cos²θ = 1 for any angle θ."
        },
        {
            "question": "tan θ is equal to:",
            "options": [
                "sin θ / cos θ",
                "cos θ / sin θ",
                "sin θ × cos θ",
                "1 / sin θ"
            ],
            "answer": "sin θ / cos θ",
            "explanation": "By definition: tan θ = sin θ / cos θ = opposite / adjacent"
        },
        {
            "question": "The value of sin 30° is:",
            "options": ["1/2", "√3/2", "1/√2", "1"],
            "answer": "1/2",
            "explanation": "Standard trigonometric value: sin 30° = 1/2"
        },
        {
            "question": "cos 60° equals:",
            "options": ["1/2", "√3/2", "1/√2", "0"],
            "answer": "1/2",
            "explanation": "Standard trigonometric value: cos 60° = 1/2"
        },
        {
            "question": "If angle of elevation is 45° and distance from tower is 20m, the height of tower is:",
            "options": ["10m", "20m", "20√2 m", "40m"],
            "answer": "20m",
            "explanation": "tan 45° = height/distance = 1. So height = distance = 20m."
        }
    ]
}


# ===========================================
# HELPER FUNCTIONS
# ===========================================

VALID_CLASS_LEVELS = ["9", "10"]

VALID_CHAPTERS_CLASS_9 = [9, 10, 11, 12, 16]
VALID_CHAPTERS_CLASS_10 = [24, 25, 26, 30]


def _validate_class_level(class_level: Optional[str]) -> str:
    """Validate class_level parameter. Default to '9' if None."""
    if class_level is None:
        return "9"  # Default to Class 9
    if class_level not in ["9", "10"]:
        raise ValidationError(
            f"Invalid class_level '{class_level}'. Valid values: '9', '10'."
        )
    return class_level


def _validate_chapter(chapter: int, class_level: str) -> int:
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
    
    return chapter


def _validate_num_questions(num: int) -> int:
    """Validate number of questions parameter."""
    if num is None:
        return 5  # Default
    if not isinstance(num, int) or num < 1 or num > 20:
        raise ValidationError(
            f"num_questions must be between 1 and 20. Got: {num}"
        )
    return num


def _get_mcq_bank(class_level: str) -> dict[int, list[dict]]:
    """Get MCQ bank for given class level."""
    if class_level == "9":
        return CLASS_9_MCQS
    else:
        return CLASS_10_MCQS


# ===========================================
# MCP TOOLS
# ===========================================

@tool()
@handle_math_error
def generate_mcqs(
    chapter: int,
    class_level: Optional[str] = "9",
    num_questions: int = 5
) -> str:
    """
    Generate MCQs for BSEK Class 9 or 10 chapter.
    
    Args:
        chapter: Chapter number (9, 10, 11, 12, 16 for Class 9; 24, 25, 26, 30 for Class 10).
        class_level: Class level - "9" or "10" (default: "9").
        num_questions: Number of MCQs to generate (1-20, default: 5).
        
    Returns:
        Formatted MCQs with options, answers, and explanations.
    """
    try:
        # Validate class_level
        class_level = _validate_class_level(class_level)
        
        # Validate chapter
        chapter = _validate_chapter(chapter, class_level)
        
        # Validate num_questions
        num_questions = _validate_num_questions(num_questions)
        
        # Get MCQ bank
        mcq_bank = _get_mcq_bank(class_level)
        
        # Get MCQs for chapter
        chapter_mcqs = mcq_bank.get(chapter, [])
        
        if not chapter_mcqs:
            return (
                f"Error: Chapter {chapter} (Class {class_level}) ke liye MCQs abhi available nahi hain.\n\n"
                f"Available chapters for Class {class_level}: {list(mcq_bank.keys())}"
            )
        
        # Select random MCQs (or all if fewer than requested)
        actual_num = min(num_questions, len(chapter_mcqs))
        selected_mcqs = random.sample(chapter_mcqs, actual_num)
        
        # Get chapter name from first MCQ context
        chapter_names = {
            9: "Congruent Triangles",
            10: "Parallelograms and Triangles",
            11: "Line and Angle Bisectors",
            12: "Sides and Angles of Triangle",
            16: "Coordinate Geometry",
            24: "Ratio and Proportion",
            25: "Chords of Circle",
            26: "Tangents to Circle",
            30: "Trigonometry"
        }
        chapter_name = chapter_names.get(chapter, f"Chapter {chapter}")
        
        # Format output
        output = f"**MCQ Practice - Chapter {chapter}** (Class {class_level})\n\n"
        output += f"**Topic**: {chapter_name}\n"
        output += f"**Questions**: {actual_num}\n\n"
        output += "=" * 50 + "\n\n"
        
        for i, mcq in enumerate(selected_mcqs, 1):
            output += f"**Q{i}**: {mcq['question']}\n\n"
            
            # Format options
            options = mcq['options']
            option_labels = ['A', 'B', 'C', 'D']
            for j, opt in enumerate(options[:4]):  # Max 4 options
                output += f"  **{option_labels[j]}**. {opt}\n"
            
            output += f"\n**Answer**: {option_labels[options.index(mcq['answer'])]}. {mcq['answer']}\n\n"
            output += f"**Explanation**: {mcq['explanation']}\n\n"
            output += "-" * 40 + "\n\n"
        
        # Add score calculation hint
        output += f"**Tip**: Apne answers check karo aur explanations padho for better understanding!\n\n"
        output += f"_Total MCQs in bank: {len(chapter_mcqs)}_"
        
        return output.strip()
    
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: MCQs generate karne mein problem hui. Check karo inputs."


@tool()
@handle_math_error
def list_mcq_chapters(class_level: str | None = "9") -> str:
    """
    List all chapters that have MCQs available.
    
    Args:
        class_level: Class level - "9" or "10" (default: "9").
        
    Returns:
        List of chapters with MCQ count.
    """
    try:
        # Validate class_level
        class_level = _validate_class_level(class_level)
        
        # Get MCQ bank
        mcq_bank = _get_mcq_bank(class_level)
        
        if not mcq_bank:
            return f"Error: Class {class_level} ke liye koi MCQs available nahi hain."
        
        # Chapter names mapping
        chapter_names = {
            9: "Congruent Triangles",
            10: "Parallelograms and Triangles",
            11: "Line and Angle Bisectors",
            12: "Sides and Angles of Triangle",
            16: "Coordinate Geometry",
            24: "Ratio and Proportion",
            25: "Chords of Circle",
            26: "Tangents to Circle",
            30: "Trigonometry"
        }
        
        output = f"**Available MCQ Chapters** (Class {class_level})\n\n"
        
        for chapter_num in sorted(mcq_bank.keys()):
            mcq_count = len(mcq_bank[chapter_num])
            chapter_name = chapter_names.get(chapter_num, f"Chapter {chapter_num}")
            output += f"  - **Chapter {chapter_num}**: {chapter_name} ({mcq_count} MCQs)\n"
        
        output += "\n_Use `generate_mcqs(chapter, class_level, num_questions)` to practice._"
        
        return output.strip()
    
    except ValidationError as e:
        return str(e)
    except Exception as e:
        return f"Error: MCQ chapters list karne mein problem hui."
