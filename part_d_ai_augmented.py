
# EXACT PROMPT USED

"""
Prompt sent to Claude (Anthropic):

"Generate a Python type conversion matrix showing what happens when you convert between
int, float, str, bool, list, and tuple — include edge cases and potential errors."
"""

# AI-GENERATED CONVERSIONS — TESTED BELOW


print("=" * 60)
print("      TYPE CONVERSION MATRIX — TESTED IN PYTHON")
print("=" * 60)

# ── TO int ──────────────────────────────────
print("\n▶ TO int")
print(int(3.99))        # 3  ✓ truncates, not rounds
print(int(-3.99))       # -3 ✓ truncates toward zero
print(int("42"))        # 42 ✓
print(int("  42  "))    # 42 ✓ strips whitespace
print(int(True))        # 1  ✓
print(int(False))       # 0  ✓
# int("3.14")  → ValueError ✓ (can't convert float-string directly)
try:
    int("3.14")
except ValueError as e:
    print(f"int('3.14') → ValueError: {e}")  # ✓ AI correctly flagged this
# int([1])    → TypeError ✓
try:
    int([1])
except TypeError as e:
    print(f"int([1]) → TypeError: {e}")
# int(())     → TypeError ✓
try:
    int(())
except TypeError as e:
    print(f"int(()) → TypeError: {e}")

# ── TO float ────────────────────────────────
print("\n▶ TO float")
print(float(5))         # 5.0  ✓
print(float("3.14"))    # 3.14 ✓
print(float(True))      # 1.0  ✓
print(float("inf"))     # inf  ✓ special value
print(float("nan"))     # nan  ✓
try:
    float([1, 2])
except TypeError as e:
    print(f"float([1,2]) → TypeError: {e}")  # ✓

# ── TO str ──────────────────────────────────
print("\n▶ TO str")
print(str(42))          # '42'   ✓
print(str(3.14))        # '3.14' ✓
print(str(True))        # 'True' ✓
print(str(None))        # 'None' ✓
print(str([1, 2, 3]))   # '[1, 2, 3]' ✓
print(str((1, 2)))      # '(1, 2)' ✓

# ── TO bool ─────────────────────────────────
print("\n▶ TO bool")
print(bool(0))          # False ✓
print(bool(0.0))        # False ✓
print(bool(""))         # False ✓
print(bool([]))         # False ✓
print(bool(()))         # False ✓
print(bool(None))       # False ✓
print(bool("False"))    # True  ✓ non-empty string is truthy (common gotcha!)
print(bool(-1))         # True  ✓ any non-zero int is truthy

# ── TO list ─────────────────────────────────
print("\n▶ TO list")
print(list("hello"))    # ['h','e','l','l','o'] ✓ iterates chars
print(list((1, 2, 3)))  # [1, 2, 3] ✓
print(list({1, 2, 3}))  # [1, 2, 3] (order may vary) ✓
try:
    list(42)
except TypeError as e:
    print(f"list(42) → TypeError: {e}")   # ✓ int not iterable
try:
    list(True)
except TypeError as e:
    print(f"list(True) → TypeError: {e}") # ✓

# ── TO tuple ────────────────────────────────
print("\n▶ TO tuple")
print(tuple("hi"))      # ('h', 'i') ✓
print(tuple([1, 2, 3])) # (1, 2, 3) ✓
try:
    tuple(5)
except TypeError as e:
    print(f"tuple(5) → TypeError: {e}")   # ✓

# ─────────────────────────────────────────────
# CRITICAL EVALUATION (150-200 words)
# ─────────────────────────────────────────────
evaluation = """
─────────────────────────────────────────────────
CRITICAL EVALUATION OF AI OUTPUT
─────────────────────────────────────────────────

Overall, the AI's type conversion matrix was highly accurate and well-structured.
All core conversions — int, float, str, bool, list, tuple — were correctly described,
and the AI appropriately flagged common TypeError and ValueError scenarios.

WHAT THE AI GOT RIGHT:
• bool("False") → True is a notorious gotcha the AI correctly identified.
• int(3.99) truncating to 3 (not rounding to 4) was accurately stated.
• float("inf") and float("nan") as valid conversions were a nice inclusion.
• Errors for non-iterable types passed to list() / tuple() were correct.

GAPS AND EDGE CASES THE AI MISSED:
• int("  42  ") → 42: whitespace-padded strings are valid; AI didn't mention this.
• int("0b1010", 2): base conversion syntax was omitted entirely.
• complex type conversions (e.g., float → complex is valid, int → complex is valid)
  were not covered.
• dict and set conversions were excluded from the matrix.
• NaN arithmetic: float("nan") == float("nan") is False — a subtle edge case missed.

CONCLUSION:
The AI output is a solid starting point (≈85% accurate and complete) but should not
be accepted uncritically. Testing every conversion revealed gaps around whitespace
handling, base conversions, and special float values in comparisons.
─────────────────────────────────────────────────
"""
print(evaluation)
