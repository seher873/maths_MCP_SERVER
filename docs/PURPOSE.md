# 📖 Project Purpose & Documentation

**MyMCPMaths - Sehr Ka Sindh Board 9th-10th Maths Helper**  
*Karachi BSEK Reduced Syllabus 2025*

---

## 🎯 Project Purpose

### Primary Goal
To provide an **AI-powered math assistance tool** for students of **Karachi Board (BSEK)** studying in **9th and 10th grades** according to the **2025 Reduced Syllabus**.

### Why This Project?

1. **Syllabus-Aligned**: Specifically designed for BSEK Karachi Board's reduced syllabus (Annexure-C for Class 9, Annexure-D for Class 10)

2. **Hinglish Support**: Explanations in Hindi+English mix for better understanding by local students

3. **Step-by-Step Solutions**: Not just answers, but detailed step-by-step explanations for:
   - Theorem proofs
   - Geometric constructions
   - Algebra problems
   - Trigonometry calculations

4. **MCP Integration**: Ready for AI client integration (Claude Desktop, etc.)

5. **Comprehensive Coverage**: 
   - 40+ math definitions
   - 20+ tools/functions
   - 50+ theorems with proofs
   - 100+ MCQs
   - Practice exercises

---

## 📚 Target Audience

| Audience | Benefit |
|----------|---------|
| **Class 9 Students** | Complete chapter coverage, theorem proofs, exercise help |
| **Class 10 Students** | Board exam preparation, MCQs, practice questions |
| **Teachers** | Ready-made explanations, construction guides |
| **Parents** | Help children with homework using step-by-step solutions |
| **AI Developers** | MCP server for math assistance integration |

---

## 🏗️ Architecture

### High-Level Design

```
┌─────────────────────────────────────────────────────────┐
│                    MCP Client                           │
│              (Claude Desktop, etc.)                     │
└────────────────────┬────────────────────────────────────┘
                     │ MCP Protocol
                     ▼
┌─────────────────────────────────────────────────────────┐
│                  MCP Server (main.py)                   │
│         FastMCP-based server with tool registry         │
└─────┬──────────────┬──────────────┬─────────────────────┘
      │              │              │
      ▼              ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────────┐
│  Core    │  │   BSEK   │  │   Utilities  │
│  Tools   │  │  Tools   │  │              │
│          │  │          │  │              │
│ - Algebra│  │ -Theorems│  │ - Exceptions │
│ - Geometry│ │ -Exercise│  │ - Helpers    │
│ - Trig   │  │ -MCQs    │  │              │
│ - Matrices│ │ -Constr. │  │              │
└──────────┘  └──────────┘  └──────────────┘
```

### Module Breakdown

| Module | Purpose | Lines |
|--------|---------|-------|
| `src/main.py` | MCP server entry point, tool registration | 50 |
| `src/definitions.py` | Math term definitions (40+ terms) | 120 |
| `src/arithmetic.py` | Basic arithmetic operations | 129 |
| `src/algebra.py` | Linear/quadratic equations, factorization | 235 |
| `src/trigonometry.py` | Trig values and identities | 185 |
| `src/geometry.py` | Coordinate geometry calculations | 207 |
| `src/matrices.py` | Matrix operations | 254 |
| `src/proportion.py` | Ratio and proportion | 280 |
| `src/sequences.py` | AP and GP sequences | 429 |
| `src/tools/theorems.py` | BSEK theorems with proofs | 542 |
| `src/tools/exercises.py` | Exercise explanations | 452 |
| `src/tools/constructions.py` | Geometric constructions | 364 |
| `src/tools/mcqs.py` | MCQ generator | 529 |
| `src/utils/helpers.py` | Utility functions | 240 |
| `src/utils/exceptions.py` | Custom exception handling | 53 |

**Total: 4,072 lines of Python code**

---

## 🔧 Technology Stack

| Component | Technology |
|-----------|------------|
| **Language** | Python 3.12+ |
| **MCP Framework** | FastMCP 0.4.x |
| **Math Engine** | SymPy 1.12+ |
| **Testing** | Custom test scripts |
| **Documentation** | Markdown |

---

## 📋 Syllabus Mapping

### Class 9 - Annexure-C (Reduced Syllabus 2025)

| Chapter | Topic | Tools Available |
|---------|-------|-----------------|
| 9 | Congruent Triangles | Theorems (4), Exercises, MCQs |
| 10 | Parallelograms and Triangles | Theorems (3), Exercises, MCQs |
| 11 | Line and Angle Bisectors | Theorems (2), Constructions (2), MCQs |
| 12 | Sides and Angles of Triangle | Theorems (2), MCQs |
| 16 | Coordinate Geometry | Theorems (2), Formulas, MCQs |

### Class 10 - Annexure-D (Reduced Syllabus 2025)

| Chapter | Topic | Tools Available |
|---------|-------|-----------------|
| 24 | Ratio and Proportion | Theorems (1), Exercises, MCQs |
| 25 | Chords of Circle | Theorems (2), Constructions (1), MCQs |
| 26 | Tangents to Circle | Theorems (2), Exercises, MCQs |
| 30 | Trigonometry | Theorems (2), Exercises, MCQs |

---

## 🚀 Getting Started

### Quick Start (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/seher873/maths_MCP_SERVER.git
cd maths_MCP_SERVER

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run tests
python test_terminal.py

# 4. Start server
python src/main.py
```

### For Students (No MCP Client)

```python
# Direct function usage
from src.definitions import get_definition
from src.algebra import solve_quadratic

# Get definition
print(get_definition("quadratic equation"))

# Solve equation
print(solve_quadratic("x^2 - 5x + 6 = 0"))
```

### For AI Developers (MCP Integration)

```json
// Claude Desktop config
{
  "mcpServers": {
    "maths": {
      "command": "python",
      "args": ["/path/to/src/main.py"]
    }
  }
}
```

---

## 📖 API Reference

### Core Functions

#### `get_definition(term: str) -> str`
Get definition of a mathematical term.

```python
>>> get_definition("quadratic equation")
"**quadratic equation**: Quadratic equation jisme variable ki highest power 2 hoti hai..."
```

#### `solve_quadratic(equation: str, var: str = "x") -> str`
Solve a quadratic equation.

```python
>>> solve_quadratic("x^2 - 5x + 6 = 0")
"**Solutions**: x = 2, x = 3"
```

#### `get_theorem(chapter: int, theorem: str, class_level: str) -> str`
Get theorem with proof steps.

```python
>>> get_theorem(9, "SAS", "9")
"**Theorem 9.1.1** (Class 9): SAS Congruence\n\n**Statement**: ...\n\n**Proof Steps**:\n  **Step 1**: ..."
```

### BSEK Functions

#### `generate_mcqs(chapter: int, class_level: str, num_questions: int) -> str`
Generate MCQs for practice.

```python
>>> generate_mcqs(9, "9", 3)
"**MCQ Practice - Chapter 9** (Class 9)\n\n**Q1**: ...\n  **A**. ...\n  **B**. ...\n\n**Answer**: A..."
```

---

## 🧪 Testing Strategy

### Test Coverage

| Test Type | File | Coverage |
|-----------|------|----------|
| Unit Tests | `test_terminal.py` | All 12 tool categories |
| Integration Tests | `test_server.py` | BSEK tools |
| Demo | `demo_complete.py` | Definitions + Solutions |

### Running Tests

```bash
# Full test suite
python test_terminal.py

# Expected output:
# ✅ Passed: 12
# ❌ Failed: 0
# 📝 Total:  12
```

---

## 🔐 Security Considerations

- ✅ No user data storage
- ✅ No external API calls
- ✅ All calculations local
- ✅ Input validation on all functions
- ✅ Error messages don't expose internals

---

## 📈 Future Enhancements

### Planned Features
- [ ] Calculus tools (differentiation, integration)
- [ ] Statistics (mean, median, mode, standard deviation)
- [ ] Graph plotting support
- [ ] Urdu language support
- [ ] Web interface
- [ ] Mobile app

### Syllabus Expansion
- [ ] Class 11-12 mathematics
- [ ] Additional BSEK chapters
- [ ] Other board syllabi (Federal, Cambridge)

---

## 🤝 Contributing

### How to Contribute

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/YourFeature`)
3. **Commit** changes (`git commit -m 'Add YourFeature'`)
4. **Push** to branch (`git push origin feature/YourFeature`)
5. **Open** a Pull Request

### Code Style Guidelines

- Use type hints
- Add docstrings
- Write Hinglish error messages
- Keep functions focused (single responsibility)
- Test before submitting

---

## 📄 License

MIT License - See LICENSE file for details.

---

## 📞 Support & Contact

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and help
- **Author**: seher873 (GitHub)

---

## 🙏 Acknowledgments

- **Karachi Board (BSEK)** for the syllabus framework
- **FastMCP** for the MCP server framework
- **SymPy** for symbolic mathematics
- **Students and teachers** for feedback

---

**Last Updated**: February 2025  
**Version**: 1.0.0
