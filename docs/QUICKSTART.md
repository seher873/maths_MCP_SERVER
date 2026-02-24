# 🚀 Quick Start Guide

**MyMCPMaths - Get Started in 5 Minutes**

---

## Step 1: Installation

### Clone Repository
```bash
git clone https://github.com/seher873/maths_MCP_SERVER.git
cd maths_MCP_SERVER
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

**Requirements:**
- Python 3.12+
- fastmcp>=0.1.0,<1.0.0
- sympy>=1.12

---

## Step 2: Verify Installation

### Run Tests
```bash
python test_terminal.py
```

**Expected Output:**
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

## Step 3: Choose Your Usage Mode

### Mode A: Direct Python Usage (For Students)

Create a Python script:

```python
# my_math_help.py
import sys
sys.path.insert(0, 'src')

from src.definitions import get_definition
from src.algebra import solve_quadratic
from src.tools.theorems import get_theorem

# Get definition
print(get_definition("quadratic equation"))

# Solve equation
print(solve_quadratic("x^2 - 5x + 6 = 0"))

# Get theorem
print(get_theorem(9, "SAS", "9"))
```

**Run:**
```bash
python my_math_help.py
```

---

### Mode B: MCP Server (For AI Clients)

**Start Server:**
```bash
python src/main.py
```

**Add to MCP Client Config:**

For Claude Desktop (`config.json`):
```json
{
  "mcpServers": {
    "maths": {
      "command": "python",
      "args": ["/path/to/maths_MCP_SERVER/src/main.py"]
    }
  }
}
```

---

## Step 4: Common Tasks

### Task 1: Solve a Quadratic Equation
```python
from src.algebra import solve_quadratic

solve_quadratic("x^2 - 4 = 0")
# Output: **Solutions**: x = -2, x = 2
```

### Task 2: Get Theorem Proof
```python
from src.tools.theorems import get_theorem

get_theorem(9, "SAS", "9")
# Output: Full theorem with step-by-step proof
```

### Task 3: Practice MCQs
```python
from src.tools.mcqs import generate_mcqs

generate_mcqs(9, "9", 5)
# Output: 5 MCQs with answers and explanations
```

### Task 4: Geometry Calculation
```python
from src.geometry import distance_points

distance_points(0, 0, 3, 4)
# Output: **Distance** = 5
```

### Task 5: Simplify Ratio
```python
from src.proportion import ratio_simplify

ratio_simplify(24, 36)
# Output: **Simplified Ratio**: 24:36 = 2:3
```

---

## Step 5: Explore Available Tools

### Run Demo
```bash
python demo_complete.py
```

### Check All Definitions
```python
from src.definitions import DEFINITIONS

for term in DEFINITIONS.keys():
    print(f"- {term}")
```

### List MCQ Chapters
```python
from src.tools.mcqs import list_mcq_chapters

print(list_mcq_chapters("9"))
print(list_mcq_chapters("10"))
```

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'fastmcp'`
**Solution:**
```bash
pip install 'fastmcp>=0.1.0,<1.0.0'
```

### Issue: `apt_pkg` error
**Solution:** This is a system error. Ignore it or use `/usr/bin/python3`.

### Issue: Server won't start
**Solution:**
```bash
# Check Python version
python --version  # Should be 3.12+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## Next Steps

1. **Read Full Documentation:**
   - `/README.md` - Project overview
   - `/docs/PURPOSE.md` - Purpose and architecture
   - `/docs/API.md` - Complete API reference

2. **Practice with Exercises:**
   ```python
   from src.tools.exercises import explain_exercise
   print(explain_exercise(9, "9.1", "9"))
   ```

3. **Generate Practice Questions:**
   ```python
   from src.tools.exercises import generate_practice_question
   print(generate_practice_question(16, "9", 5))
   ```

---

## Quick Reference Card

| Task | Function | Example |
|------|----------|---------|
| Definition | `get_definition()` | `get_definition("matrix")` |
| Solve Linear | `solve_linear()` | `solve_linear("2x + 5 = 11")` |
| Solve Quadratic | `solve_quadratic()` | `solve_quadratic("x^2 - 4 = 0")` |
| Trig Value | `trig_value()` | `trig_value("sin", 30)` |
| Distance | `distance_points()` | `distance_points(0,0,3,4)` |
| Theorem | `get_theorem()` | `get_theorem(9, "SAS", "9")` |
| MCQs | `generate_mcqs()` | `generate_mcqs(9, "9", 3)` |
| AP Sequence | `arithmetic_sequence()` | `arithmetic_sequence(2, 3, 5)` |

---

## Support

- **GitHub Issues**: https://github.com/seher873/maths_MCP_SERVER/issues
- **Documentation**: `/docs` folder

---

**Happy Learning! 📚✨**
