# 📚 MyMCPMaths - MCP Math Server

**Sehr Ka Sindh Board 9th-10th Maths Helper**  
*Karachi BSEK Reduced Syllabus 2025*

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![FastMCP](https://img.shields.io/badge/FastMCP-0.4.1-green.svg)](https://github.com/jlowin/fastmcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 Overview

MyMCPMaths is a **Model Context Protocol (MCP) math server** designed for **9th-10th grade students** following the **Karachi Board (BSEK) Reduced Syllabus 2025**. 

It provides:
- ✅ **Math definitions** in Hinglish (Hindi + English mix)
- ✅ **Step-by-step solutions** for algebra, geometry, trigonometry
- ✅ **Theorem proofs** with detailed steps
- ✅ **Exercise explanations** for BSEK chapters
- ✅ **MCQ practice** with answers and explanations
- ✅ **Geometric constructions** with step-by-step guides

---

## 🚀 Features

### Core Math Tools
| Category | Tools |
|----------|-------|
| **Definitions** | `get_definition()` - Math term definitions |
| **Arithmetic** | `basic_arithmetic()`, `simplify_expression()`, `evaluate_expression()` |
| **Algebra** | `solve_linear()`, `solve_quadratic()`, `factorize()`, `expand_expression()` |
| **Trigonometry** | `trig_value()`, `trig_identity()` |
| **Geometry** | `distance_points()`, `midpoint()`, `slope_points()`, `area_triangle()` |
| **Matrices** | `matrix_determinant()`, `matrix_multiply()`, `matrix_transpose()`, `matrix_add()` |
| **Proportion** | `proportion_solve()`, `ratio_simplify()` |
| **Sequences** | `arithmetic_sequence()`, `geometric_sequence()`, `find_ap()`, `find_gp()` |

### BSEK Syllabus Tools (Class 9 & 10)
| Category | Tools |
|----------|-------|
| **Theorems** | `get_theorem()` - Geometry theorems with proofs |
| **Exercises** | `explain_exercise()`, `generate_practice_question()` |
| **Constructions** | `explain_construction()`, `list_constructions()` |
| **MCQs** | `generate_mcqs()`, `list_mcq_chapters()` |

---

## 📋 Syllabus Coverage

### Class 9 (Annexure-C Reduced)
| Chapter | Topic |
|---------|-------|
| 9 | Congruent Triangles (SAS, ASA, SSS, RHS) |
| 10 | Parallelograms and Triangles |
| 11 | Line and Angle Bisectors |
| 12 | Sides and Angles of Triangle |
| 16 | Coordinate Geometry |

### Class 10 (Annexure-D Reduced)
| Chapter | Topic |
|---------|-------|
| 24 | Ratio and Proportion |
| 25 | Chords of Circle |
| 26 | Tangents to Circle |
| 30 | Trigonometry |

---

## 🛠️ Installation

### Prerequisites
- Python 3.12 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/seher873/maths_MCP_SERVER.git
cd maths_MCP_SERVER
```

### Step 2: Create Virtual Environment
```bash
# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🏃 Running the Server

### Option 1: Run MCP Server (for AI Clients)
```bash
# From project root directory
python src/main.py

# Or using module syntax
python -m src.main
```

### Option 2: Direct Function Testing
```bash
# Run terminal test suite
python test_terminal.py

# Run legacy test script
python test_server.py

# Run complete demo
python demo_complete.py
```

---

## 📖 Usage Examples

### 1. Get Math Definition
```python
from src.definitions import get_definition

print(get_definition("quadratic equation"))
# Output: **quadratic equation**: Quadratic equation jisme variable ki 
# highest power 2 hoti hai (jaise ax² + bx + c = 0).
```

### 2. Solve Quadratic Equation
```python
from src.algebra import solve_quadratic

print(solve_quadratic("x^2 - 5x + 6 = 0"))
# Output: **Solutions**: x = 2, x = 3
```

### 3. Get Theorem with Proof
```python
from src.tools.theorems import get_theorem

print(get_theorem(9, "SAS", "9"))
# Output: Full theorem statement + 7-step proof
```

### 4. Generate MCQs
```python
from src.tools.mcqs import generate_mcqs

print(generate_mcqs(9, "9", 3))
# Output: 3 MCQs with options, answers, and explanations
```

### 5. Explain Construction
```python
from src.tools.constructions import explain_construction

print(explain_construction("angle_bisector", "9"))
# Output: Step-by-step construction guide
```

---

## 🧪 Testing

### Run All Tests
```bash
# Comprehensive terminal test
python test_terminal.py

# Legacy test script
python test_server.py
```

### Expected Output
```
======================================================================
  📊 TEST SUMMARY
======================================================================

  ✅ Passed: 12
  ❌ Failed: 0
  📝 Total:  12

  🎉 All tests passed! Project is working correctly!
```

---

## 📁 Project Structure

```
MyMCPMaths/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── test_server.py           # Legacy test script
├── test_terminal.py         # Terminal test suite
├── demo_complete.py         # Complete demo with definitions + solutions
├── src/
│   ├── __init__.py
│   ├── main.py              # MCP server entry point
│   ├── definitions.py       # Math term definitions
│   ├── arithmetic.py        # Basic arithmetic operations
│   ├── algebra.py           # Linear/quadratic equations
│   ├── trigonometry.py      # Trig values and identities
│   ├── geometry.py          # Coordinate geometry
│   ├── matrices.py          # Matrix operations
│   ├── proportion.py        # Ratio and proportion
│   ├── sequences.py         # AP and GP sequences
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── theorems.py      # BSEK theorems
│   │   ├── exercises.py     # Exercise explanations
│   │   ├── constructions.py # Geometric constructions
│   │   └── mcqs.py          # MCQ generator
│   └── utils/
│       ├── __init__.py
│       ├── exceptions.py    # Custom exceptions
│       └── helpers.py       # Utility functions
└── .venv/                   # Virtual environment
```

---

## 🔧 Extending the Server

### Add a New Tool Category

1. **Create new file** in `src/`, e.g., `src/statistics.py`:
```python
from fastmcp import tool
from .main import mcp


@mcp.tool()
def mean(values: list[float]) -> str:
    """Calculate the mean of values."""
    if not values:
        return "Error: Empty list nahi ho sakta."
    result = sum(values) / len(values)
    return f"**Mean**: {result}"
```

2. **Import in `main.py`**:
```python
from . import statistics  # Add this line
```

### Best Practices
- ✅ Use **Hinglish** for error messages
- ✅ Add **type hints** for clarity
- ✅ Return **markdown-formatted** output
- ✅ Handle errors **gracefully**

---

## 🎯 MCP Integration

### For AI Clients (Claude Desktop, etc.)

Add to your MCP client configuration:

```json
{
  "mcpServers": {
    "maths": {
      "command": "python",
      "args": ["/path/to/MyMCPMaths/src/main.py"]
    }
  }
}
```

---

## 📝 Available Tools Reference

### Definitions
| Tool | Description |
|------|-------------|
| `get_definition(term)` | Get definition of math terms |

### Arithmetic
| Tool | Description |
|------|-------------|
| `basic_arithmetic(expression)` | Evaluate arithmetic expressions |
| `simplify_expression(expression)` | Simplify mathematical expressions |
| `evaluate_expression(expression, **vars)` | Evaluate with variable values |

### Algebra
| Tool | Description |
|------|-------------|
| `solve_linear(equation, var)` | Solve linear equations |
| `solve_quadratic(equation, var)` | Solve quadratic equations |
| `simplify_or_factor(expression)` | Auto simplify or factor |
| `factorize(expression)` | Factorize polynomials |
| `expand_expression(expression)` | Expand expressions |

### Trigonometry
| Tool | Description |
|------|-------------|
| `trig_value(function, angle)` | Calculate sin, cos, tan, etc. |
| `trig_identity(identity)` | Verify trig identities |

### Geometry
| Tool | Description |
|------|-------------|
| `distance_points(x1, y1, x2, y2)` | Distance between two points |
| `midpoint(x1, y1, x2, y2)` | Midpoint of two points |
| `slope_points(x1, y1, x2, y2)` | Slope of line through two points |
| `area_triangle(x1, y1, x2, y2, x3, y3)` | Area of triangle |

### Matrices
| Tool | Description |
|------|-------------|
| `matrix_determinant(matrix)` | Calculate determinant |
| `matrix_multiply(matrix1, matrix2)` | Multiply matrices |
| `matrix_transpose(matrix)` | Transpose of matrix |
| `matrix_add(matrix1, matrix2)` | Add matrices |

### Proportion
| Tool | Description |
|------|-------------|
| `proportion_solve(a, b, c, d, proportion)` | Solve proportions |
| `ratio_simplify(a, b)` | Simplify ratios |

### Sequences
| Tool | Description |
|------|-------------|
| `arithmetic_sequence(a, d, n, term, sum_n)` | AP calculations |
| `geometric_sequence(a, r, n, term, sum_n)` | GP calculations |
| `find_ap(a1, a2, an, n, d)` | Find unknowns in AP |
| `find_gp(a1, a2, an, n, r)` | Find unknowns in GP |

### BSEK Tools
| Tool | Description |
|------|-------------|
| `get_theorem(chapter, theorem, class_level)` | Get theorem with proof |
| `explain_exercise(chapter, exercise, class_level)` | Exercise explanation |
| `generate_practice_question(chapter, class_level, num)` | Practice questions |
| `explain_construction(type, class_level)` | Construction steps |
| `list_constructions(class_level)` | List all constructions |
| `generate_mcqs(chapter, class_level, num)` | Generate MCQs |
| `list_mcq_chapters(class_level)` | List MCQ chapters |

---

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'apt_pkg'`
**Solution:** This is a system error, not related to the project. Ignore it or run with `/usr/bin/python3`.

### Issue: `fastmcp` import hangs
**Solution:** Ensure you have `fastmcp>=0.1.0,<1.0.0` installed:
```bash
pip install 'fastmcp>=0.1.0,<1.0.0'
```

### Issue: Tools not registering
**Solution:** Check that all modules are imported in `src/main.py`.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Seher**  
Karachi Board (BSEK) Maths Helper for 9th-10th Grade Students

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Contact: seher873 (GitHub)

---

## 🎓 Educational Purpose

This project is designed to help **Karachi Board (BSEK) students** prepare for their 9th-10th grade mathematics exams according to the **2025 Reduced Syllabus**.

**Happy Learning! 📚✨**
