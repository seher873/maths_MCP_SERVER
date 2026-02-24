#!/usr/bin/env python3
"""
Terminal Test Script for MyMCPMaths

Direct function calls se tools ko test karta hai.
Use: python test_terminal.py
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# ===========================================
# IMPORT ALL TOOLS
# ===========================================
from src.definitions import get_definition
from src.arithmetic import basic_arithmetic, simplify_expression, evaluate_expression
from src.algebra import solve_linear, solve_quadratic, factorize, expand_expression
from src.trigonometry import trig_value, trig_identity
from src.geometry import distance_points, midpoint, area_triangle
from src.matrices import matrix_determinant, matrix_multiply
from src.proportion import proportion_solve, ratio_simplify
from src.sequences import arithmetic_sequence, geometric_sequence
from src.tools.theorems import get_theorem
from src.tools.exercises import explain_exercise, generate_practice_question
from src.tools.constructions import explain_construction, list_constructions
from src.tools.mcqs import generate_mcqs, list_mcq_chapters


def print_header(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def print_result(func_name, result):
    print(f"▶ {func_name}:")
    print(result)
    print()


def main():
    print_header("📚 MyMCPMaths - Terminal Test Suite")
    
    tests_passed = 0
    tests_failed = 0
    
    # ===========================================
    # TEST 1: DEFINITIONS
    # ===========================================
    print_header("1️⃣ DEFINITIONS")
    try:
        result = get_definition("quadratic equation")
        print_result("get_definition('quadratic equation')", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 2: ARITHMETIC
    # ===========================================
    print_header("2️⃣ ARITHMETIC")
    try:
        result = basic_arithmetic("2 + 3 * 4")
        print_result("basic_arithmetic('2 + 3 * 4')", result)
        
        result = simplify_expression("2*x + 3*x")
        print_result("simplify_expression('2*x + 3*x')", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 3: ALGEBRA
    # ===========================================
    print_header("3️⃣ ALGEBRA")
    try:
        result = solve_linear("2x + 5 = 11")
        print_result("solve_linear('2x + 5 = 11')", result)
        
        result = solve_quadratic("x^2 - 4 = 0")
        print_result("solve_quadratic('x^2 - 4 = 0')", result)
        
        result = factorize("x^2 - 9")
        print_result("factorize('x^2 - 9')", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 4: TRIGONOMETRY
    # ===========================================
    print_header("4️⃣ TRIGONOMETRY")
    try:
        result = trig_value("sin", 30)
        print_result("trig_value('sin', 30)", result)
        
        result = trig_value("cos", "pi/3")
        print_result("trig_value('cos', 'pi/3')", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 5: GEOMETRY
    # ===========================================
    print_header("5️⃣ GEOMETRY")
    try:
        result = distance_points(0, 0, 3, 4)
        print_result("distance_points(0, 0, 3, 4)", result)
        
        result = midpoint(1, 2, 5, 6)
        print_result("midpoint(1, 2, 5, 6)", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 6: MATRICES
    # ===========================================
    print_header("6️⃣ MATRICES")
    try:
        matrix = [[1, 2], [3, 4]]
        result = matrix_determinant(matrix)
        print_result(f"matrix_determinant({matrix})", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 7: PROPORTION
    # ===========================================
    print_header("7️⃣ PROPORTION")
    try:
        result = ratio_simplify(12, 18)
        print_result("ratio_simplify(12, 18)", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 8: SEQUENCES
    # ===========================================
    print_header("8️⃣ SEQUENCES")
    try:
        result = arithmetic_sequence(a=2, d=3, n=5)
        print_result("arithmetic_sequence(a=2, d=3, n=5)", result)
        
        result = geometric_sequence(a=2, r=2, n=5)
        print_result("geometric_sequence(a=2, r=2, n=5)", result)
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 9: THEOREMS
    # ===========================================
    print_header("9️⃣ THEOREMS")
    try:
        result = get_theorem(9, "SAS", "9")
        print_result("get_theorem(9, 'SAS', '9')", result[:500] + "...")
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 10: EXERCISES
    # ===========================================
    print_header("🔟 EXERCISES")
    try:
        result = explain_exercise(9, "9.1", "9")
        print_result("explain_exercise(9, '9.1', '9')", result[:500] + "...")
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 11: CONSTRUCTIONS
    # ===========================================
    print_header("1️⃣1️⃣ CONSTRUCTIONS")
    try:
        result = explain_construction("angle_bisector", "9")
        print_result("explain_construction('angle_bisector', '9')", result[:500] + "...")
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # TEST 12: MCQs
    # ===========================================
    print_header("1️⃣2️⃣ MCQs")
    try:
        result = generate_mcqs(9, "9", 2)
        print_result("generate_mcqs(9, '9', 2)", result[:500] + "...")
        tests_passed += 1
    except Exception as e:
        print(f"❌ FAILED: {e}")
        tests_failed += 1
    
    # ===========================================
    # FINAL SUMMARY
    # ===========================================
    print_header("📊 TEST SUMMARY")
    print(f"  ✅ Passed: {tests_passed}")
    print(f"  ❌ Failed: {tests_failed}")
    print(f"  📝 Total:  {tests_passed + tests_failed}")
    print()
    
    if tests_failed == 0:
        print("  🎉 All tests passed! Project is working correctly!")
    else:
        print(f"  ⚠️  {tests_failed} test(s) failed. Check errors above.")
    
    print()
    print("=" * 70)


if __name__ == "__main__":
    main()
