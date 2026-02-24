# 🔌 API Documentation

**MyMCPMaths - Complete API Reference**  
*Version 1.0.0*

---

## Table of Contents

1. [Overview](#overview)
2. [Core Math Tools](#core-math-tools)
3. [BSEK Syllabus Tools](#bsek-syllabus-tools)
4. [Error Handling](#error-handling)
5. [Examples](#examples)

---

## Overview

### Base URL (MCP Server)
```
python src/main.py
```

### Protocol
- **MCP (Model Context Protocol)**
- All tools return markdown-formatted strings
- Hinglish (Hindi + English) for explanations

---

## Core Math Tools

### 1. Definitions (`src/definitions.py`)

#### `get_definition(term: str) -> str`

Get the definition of a mathematical term.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `term` | `str` | Yes | Mathematical term to look up |

**Returns:** `str` - Definition in markdown format

**Example:**
```python
from src.definitions import get_definition

result = get_definition("quadratic equation")
print(result)
# Output: **quadratic equation**: Quadratic equation jisme variable ki 
# highest power 2 hoti hai (jaise ax² + bx + c = 0).
```

**Available Terms:**
- variable, constant, coefficient, term, expression, equation
- polynomial, linear equation, quadratic equation, factor
- integer, rational number, irrational number, prime number
- lcm, hcf, gcd, matrix, determinant, sequence, etc.

---

### 2. Arithmetic (`src/arithmetic.py`)

#### `basic_arithmetic(expression: str) -> str`

Evaluate a basic arithmetic expression.

**Parameters:**
| Name | Type | Required | Description |
|------|------|----------|-------------|
| `expression` | `str` | Yes | Arithmetic expression (+, -, *, /, **, sqrt) |

**Example:**
```python
basic_arithmetic("2 + 3 * 4")
# Output: **Result**: 14
```

#### `simplify_expression(expression: str) -> str`

Simplify a mathematical expression.

**Example:**
```python
simplify_expression("2*x + 3*x")
# Output: **Simplified**: 5*x
```

#### `evaluate_expression(expression: str, **variables) -> str`

Evaluate expression with given variable values.

**Example:**
```python
evaluate_expression("2*x + y", x=3, y=4)
# Output: **Result** (x=3, y=4): 10
```

---

### 3. Algebra (`src/algebra.py`)

#### `solve_linear(equation: str, var: str = "x") -> str`

Solve a linear equation.

**Parameters:**
| Name | Type | Default | Description |
|------|------|---------|-------------|
| `equation` | `str` | - | Linear equation (must contain '=') |
| `var` | `str` | `"x"` | Variable name |

**Example:**
```python
solve_linear("2x + 5 = 11")
# Output: **Solution**: x = 3
```

#### `solve_quadratic(equation: str, var: str = "x") -> str`

Solve a quadratic equation.

**Example:**
```python
solve_quadratic("x^2 - 5x + 6 = 0")
# Output: **Solutions**: x = 2, x = 3
```

#### `factorize(expression: str) -> str`

Factorize an algebraic expression.

**Example:**
```python
factorize("x^2 - 9")
# Output: **Factored Form**: (x - 3)*(x + 3)
```

#### `expand_expression(expression: str) -> str`

Expand an algebraic expression.

**Example:**
```python
expand_expression("(x + 2)*(x - 3)")
# Output: **Expanded Form**: x^2 - x - 6
```

---

### 4. Trigonometry (`src/trigonometry.py`)

#### `trig_value(function: str, angle: str | float | int) -> str`

Calculate trigonometric function value.

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `function` | `str` | sin, cos, tan, cot, sec, cosec |
| `angle` | `str/float/int` | Angle in degrees or radians |

**Example:**
```python
trig_value("sin", 30)
# Output: **sin(30°)** = 1/2 ≈ 0.5

trig_value("cos", "pi/3")
# Output: **cos(pi/3)** = 1/2
```

#### `trig_identity(identity: str) -> str`

Verify a trigonometric identity.

**Example:**
```python
trig_identity("sin^2(x) + cos^2(x) = 1")
# Output: ✓ **Pythagorean Identity**: sin²(x) + cos²(x) = 1
```

---

### 5. Geometry (`src/geometry.py`)

#### `distance_points(x1, y1, x2, y2) -> str`

Calculate distance between two points.

**Example:**
```python
distance_points(0, 0, 3, 4)
# Output: **Distance** between (0, 0) aur (3, 4) = 5
```

#### `midpoint(x1, y1, x2, y2) -> str`

Calculate midpoint of two points.

**Example:**
```python
midpoint(1, 2, 5, 6)
# Output: **Midpoint** of (1, 2) aur (5, 6) = (3, 4)
```

#### `area_triangle(x1, y1, x2, y2, x3, y3) -> str`

Calculate area of triangle.

**Example:**
```python
area_triangle(0, 0, 4, 0, 0, 3)
# Output: **Area** = 6 square units
```

---

### 6. Matrices (`src/matrices.py`)

#### `matrix_determinant(matrix: list[list]) -> str`

Calculate determinant of a square matrix.

**Example:**
```python
matrix_determinant([[1, 2], [3, 4]])
# Output: **Determinant** of 2x2 matrix = -2
```

#### `matrix_multiply(matrix1, matrix2) -> str`

Multiply two matrices.

**Example:**
```python
matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]])
# Output: **Product** (2x2) × (2x2) = (2x2) matrix:
# [19, 22]
# [43, 50]
```

#### `matrix_transpose(matrix) -> str`

Calculate transpose of a matrix.

**Example:**
```python
matrix_transpose([[1, 2], [3, 4]])
# Output: **Transpose** of 2x2 matrix = 2x2 matrix:
# [1, 3]
# [2, 4]
```

---

### 7. Proportion (`src/proportion.py`)

#### `proportion_solve(a, b, c, d, proportion) -> str`

Solve a proportion problem.

**Example:**
```python
proportion_solve(a=3, b=4, c=6, d='x')
# Output: **Solution**: d = 8
```

#### `ratio_simplify(a, b) -> str`

Simplify a ratio.

**Example:**
```python
ratio_simplify(24, 36)
# Output: **Simplified Ratio**: 24:36 = 2:3
```

---

### 8. Sequences (`src/sequences.py`)

#### `arithmetic_sequence(a, d, n, term, sum_n) -> str`

Calculate AP terms and sum.

**Example:**
```python
arithmetic_sequence(a=2, d=3, n=5)
# Output: **AP Sequence**: 2, 5, 8, 11, 14
```

#### `geometric_sequence(a, r, n, term, sum_n) -> str`

Calculate GP terms and sum.

**Example:**
```python
geometric_sequence(a=2, r=2, n=5)
# Output: **GP Sequence**: 2, 4, 8, 16, 32
```

---

## BSEK Syllabus Tools

### 9. Theorems (`src/tools/theorems.py`)

#### `get_theorem(chapter: int, theorem_name: str, class_level: str) -> str`

Get theorem statement and proof.

**Parameters:**
| Name | Type | Description |
|------|------|-------------|
| `chapter` | `int` | Chapter number (9, 10, 11, 12, 16 for Class 9; 24, 25, 26, 30 for Class 10) |
| `theorem_name` | `str` | Theorem name or ID (e.g., "SAS", "9.1.1") |
| `class_level` | `str` | "9", "10", or None |

**Example:**
```python
get_theorem(9, "SAS", "9")
# Output: Full theorem with 7 proof steps
```

---

### 10. Exercises (`src/tools/exercises.py`)

#### `explain_exercise(chapter: int, exercise_num: str, class_level: str) -> str`

Get exercise explanation.

**Example:**
```python
explain_exercise(9, "9.1", "9")
# Output: Exercise description + sample questions
```

#### `generate_practice_question(chapter: int, class_level: str, num: int) -> str`

Generate practice questions.

**Example:**
```python
generate_practice_question(16, "9", 2)
# Output: 2 practice questions with solutions
```

---

### 11. Constructions (`src/tools/constructions.py`)

#### `explain_construction(construction_type: str, class_level: str) -> str`

Get construction steps.

**Example:**
```python
explain_construction("angle_bisector", "9")
# Output: 6-step construction guide
```

#### `list_constructions(class_level: str) -> str`

List all available constructions.

**Example:**
```python
list_constructions("9")
# Output: List of 7 constructions for Class 9
```

---

### 12. MCQs (`src/tools/mcqs.py`)

#### `generate_mcqs(chapter: int, class_level: str, num_questions: int) -> str`

Generate MCQs for practice.

**Example:**
```python
generate_mcqs(9, "9", 3)
# Output: 3 MCQs with options, answers, explanations
```

#### `list_mcq_chapters(class_level: str) -> str`

List chapters with MCQs.

**Example:**
```python
list_mcq_chapters("9")
# Output: List of 5 chapters with MCQ counts
```

---

## Error Handling

### Error Response Format

All errors return markdown-formatted strings:

```
Error: <Message in Hinglish>
```

### Common Errors

| Error | Message |
|-------|---------|
| Empty input | `Error: Expression khali nahi ho sakta.` |
| Invalid class | `Error: Invalid class_level '11'. Valid values: '9', '10'.` |
| Invalid chapter | `Error: Chapter 99 Class 9 ke syllabus mein nahi hai.` |
| Parse error | `Error: Equation ko parse nahi kiya ja saka.` |

---

## Examples

### Complete Workflow Example

```python
import sys
sys.path.insert(0, 'src')

from src.definitions import get_definition
from src.algebra import solve_quadratic, factorize
from src.tools.theorems import get_theorem
from src.tools.mcqs import generate_mcqs

# 1. Get definition
print(get_definition("quadratic equation"))

# 2. Solve equation
print(solve_quadratic("x^2 - 5x + 6 = 0"))

# 3. Factorize
print(factorize("x^2 - 9"))

# 4. Get theorem
print(get_theorem(9, "SAS", "9"))

# 5. Generate MCQs
print(generate_mcqs(9, "9", 3))
```

---

## Rate Limits

- No rate limits (local server)
- All calculations are local
- No external API calls

---

## Support

For issues or questions:
- GitHub Issues: https://github.com/seher873/maths_MCP_SERVER/issues
- Documentation: `/docs` folder

---

**Last Updated**: February 2025  
**Version**: 1.0.0
