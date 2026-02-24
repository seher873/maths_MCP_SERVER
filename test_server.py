"""
Test script for MyMCPMaths MCP Server.

Direct function calls se test karta hai (without MCP client).
"""

import sys
import os

# Add src directory to path
src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src')
sys.path.insert(0, src_path)

# Test imports
print("=" * 50)
print("Testing MyMCPMaths Server Functions")
print("=" * 50)

# ===========================================
# Test Theorems
# ===========================================
print("\n--- Testing Theorems ---")
from tools.theorems import get_theorem

result = get_theorem(9, "SAS", "9")
print(f"\nget_theorem(9, 'SAS', '9'):\n{result}")

result = get_theorem(10, None, "9")
print(f"\nget_theorem(10, None, '9'):\n{result}")

result = get_theorem(26, "Tangent", "10")
print(f"\nget_theorem(26, 'Tangent', '10'):\n{result}")

# ===========================================
# Test Exercises
# ===========================================
print("\n--- Testing Exercises ---")
from tools.exercises import explain_exercise, generate_practice_question

result = explain_exercise(9, "9.1", "9")
print(f"\nexplain_exercise(9, '9.1', '9'):\n{result}")

result = generate_practice_question(16, "9", 2)
print(f"\ngenerate_practice_question(16, '9', 2):\n{result}")

# ===========================================
# Test Constructions
# ===========================================
print("\n--- Testing Constructions ---")
from tools.constructions import explain_construction, list_constructions

result = explain_construction("angle_bisector", "9")
print(f"\nexplain_construction('angle_bisector', '9'):\n{result}")

result = list_constructions("10")
print(f"\nlist_constructions('10'):\n{result}")

# ===========================================
# Test MCQs
# ===========================================
print("\n--- Testing MCQs ---")
from tools.mcqs import generate_mcqs, list_mcq_chapters

result = generate_mcqs(9, "9", 3)
print(f"\ngenerate_mcqs(9, '9', 3):\n{result}")

result = list_mcq_chapters("10")
print(f"\nlist_mcq_chapters('10'):\n{result}")

# ===========================================
# Test Error Handling
# ===========================================
print("\n--- Testing Error Handling ---")

result = get_theorem(99, None, "9")
print(f"\nget_theorem(99, None, '9') - Invalid chapter:\n{result}")

result = explain_exercise(9, "", "9")
print(f"\nexplain_exercise(9, '', '9') - Empty exercise:\n{result}")

result = generate_mcqs(9, "11", 5)
print(f"\ngenerate_mcqs(9, '11', 5) - Invalid class:\n{result}")

print("\n" + "=" * 50)
print("✅ All Tests Completed!")
print("=" * 50)
