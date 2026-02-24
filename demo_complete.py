#!/usr/bin/env python3
"""
Complete Demo - Definitions + Step-by-Step Solutions
"""

import sys
sys.path.insert(0, 'src')

from src.definitions import get_definition
from src.algebra import solve_quadratic, factorize
from src.trigonometry import trig_value, trig_identity
from src.geometry import distance_points
from src.tools.theorems import get_theorem

print("=" * 70)
print("  📚 MyMCPMaths - Definition + Solution Demo")
print("=" * 70)

# ===========================================
# EXAMPLE 1: Quadratic Equation
# ===========================================
print("\n" + "=" * 70)
print("  1️⃣ QUADRATIC EQUATION")
print("=" * 70)

print("\n📖 DEFINITION:")
print(get_definition("quadratic equation"))

print("\n✏️  SOLUTION (Step-by-Step):")
print(solve_quadratic("x^2 - 5x + 6 = 0"))

print("\n✏️  FACTORIZATION:")
print(factorize("x^2 - 9"))

# ===========================================
# EXAMPLE 2: Trigonometry
# ===========================================
print("\n" + "=" * 70)
print("  2️⃣ TRIGONOMETRY")
print("=" * 70)

print("\n📖 DEFINITION:")
print(get_definition("tangent"))

print("\n📐 PYTHAGOREAN IDENTITY:")
print(get_definition("pythagorean identity"))

print("\n✏️  CALCULATION:")
print(trig_value("sin", 30))

print("\n✏️  IDENTITY VERIFICATION:")
print(trig_identity("sin^2(x) + cos^2(x) = 1"))

# ===========================================
# EXAMPLE 3: Geometry
# ===========================================
print("\n" + "=" * 70)
print("  3️⃣ GEOMETRY")
print("=" * 70)

print("\n📖 DEFINITION:")
print(get_definition("triangle"))

print("\n📖 DISTANCE FORMULA:")
print(get_definition("distance formula"))

print("\n✏️  CALCULATION:")
print(distance_points(0, 0, 3, 4))

# ===========================================
# EXAMPLE 4: Theorem with Proof
# ===========================================
print("\n" + "=" * 70)
print("  4️⃣ THEOREM WITH PROOF")
print("=" * 70)

print("\n📖 CHAPTER INFO:")
print(get_theorem(16, None, "9")[:300])

print("\n✏️  THEOREM + PROOF STEPS:")
print(get_theorem(16, "Distance", "9"))

# ===========================================
# EXAMPLE 5: Sequences
# ===========================================
print("\n" + "=" * 70)
print("  5️⃣ ARITHMETIC PROGRESSION")
print("=" * 70)

print("\n📖 DEFINITION:")
print(get_definition("arithmetic progression"))

from src.sequences import arithmetic_sequence
print("\n✏️  SEQUENCE (a=2, d=3, n=5):")
print(arithmetic_sequence(a=2, d=3, n=5))

# ===========================================
# EXAMPLE 6: Ratio & Proportion
# ===========================================
print("\n" + "=" * 70)
print("  6️⃣ RATIO & PROPORTION")
print("=" * 70)

print("\n📖 DEFINITIONS:")
print(get_definition("ratio"))
print(get_definition("proportion"))

from src.proportion import ratio_simplify
print("\n✏️  SIMPLIFY RATIO 24:36:")
print(ratio_simplify(24, 36))

print("\n" + "=" * 70)
print("  ✅ Demo Complete!")
print("=" * 70)
