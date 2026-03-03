

# Q1 — Data Types Deep Dive (Answers & Verification)


"""
CONCEPTUAL ANSWERS (predict BEFORE running):

print(type(True))
  → <class 'bool'>
  Reason: True is a boolean literal; type() returns its class.

print(isinstance(True, int))
  → True
  Reason: In Python, bool is a SUBCLASS of int. True is an instance of int.

print(True + True + False)
  → 2
  Reason: True == 1, False == 0 in arithmetic. So 1 + 1 + 0 = 2.

print(int(3.99))
  → 3
  Reason: int() TRUNCATES (not rounds) toward zero. No rounding occurs.

print(bool("False"))
  → True
  Reason: bool() on a non-empty string is always True. "False" is non-empty.

print(bool(""))
  → False
  Reason: Empty string is a falsy value in Python.

print(0.1 + 0.2 == 0.3)
  → False
  Reason: Floating-point numbers use binary representation (IEEE 754).
  0.1 and 0.2 cannot be represented exactly, so their sum is
  0.30000000000000004, which is not equal to 0.3.

print("5" + "3")
  → 53
  Reason: + on two strings is concatenation, not addition.

print(5 + 3)
  → 8
  Reason: + on two ints is arithmetic addition.
"""

print("─── Q1 Verification ───")
print(type(True))           # <class 'bool'>
print(isinstance(True, int))  # True
print(True + True + False)  # 2
print(int(3.99))            # 3
print(bool("False"))        # True
print(bool(""))             # False
print(0.1 + 0.2 == 0.3)     # False
print("5" + "3")            # 53
print(5 + 3)                # 8


# ─────────────────────────────────────────────
# Q2 — analyze_value() function
# ─────────────────────────────────────────────

def analyze_value(value: object) -> str:
    """
    Analyze any Python value and return a formatted summary string.

    Includes: the value itself, its type name, truthiness, and length (if applicable).

    Args:
        value: Any Python object.

    Returns:
        A formatted string: "Value: X | Type: Y | Truthy: Z | Length: W"

    Examples:
        >>> analyze_value(42)
        'Value: 42 | Type: int | Truthy: True | Length: N/A'
        >>> analyze_value("")
        'Value:  | Type: str | Truthy: False | Length: 0'
        >>> analyze_value([1, 2, 3])
        'Value: [1, 2, 3] | Type: list | Truthy: True | Length: 3'
    """
    type_name = type(value).__name__
    is_truthy = bool(value)

    try:
        length = len(value)
        length_str = str(length)
    except TypeError:
        length_str = "N/A"

    return f"Value: {value} | Type: {type_name} | Truthy: {is_truthy} | Length: {length_str}"


print("\n─── Q2 analyze_value() Tests ───")
print(analyze_value(42))           # Value: 42 | Type: int | Truthy: True | Length: N/A
print(analyze_value(""))           # Value:  | Type: str | Truthy: False | Length: 0
print(analyze_value([1, 2, 3]))    # Value: [1, 2, 3] | Type: list | Truthy: True | Length: 3
print(analyze_value(0))            # Value: 0 | Type: int | Truthy: False | Length: N/A
print(analyze_value(None))         # Value: None | Type: NoneType | Truthy: False | Length: N/A
print(analyze_value((1, 2)))       # Value: (1, 2) | Type: tuple | Truthy: True | Length: 2
print(analyze_value({"a": 1}))     # Value: {'a': 1} | Type: dict | Truthy: True | Length: 1


# ─────────────────────────────────────────────
# Q3 — Bug Fixes (4 bugs identified and fixed)
# ─────────────────────────────────────────────

"""
ORIGINAL BUGGY CODE:
────────────────────
name = input("Name: ")
age = input("Age: ")              # Bug 1: input() returns str; age is a string

if age >= 18:                     # Bug 2: comparing str to int → TypeError
    status = "Adult"
else:
    status = "Minor"

print(f"name is {age} years old and is a {status}")   # Bug 3: should use `name`, not literal "name"
print(f"In 5 years: {age + 5}")  # Bug 4: can't add int to str; age is still str
print(f"Score: {score:.0}")      # Bug 5 (bonus): format spec ".0" is invalid for float; should be ".0f"

FIXES:
  Bug 1 & 2 → Cast age to int: age = int(input("Age: "))
  Bug 3      → Use the variable: f"{name} is {age} years old..."
  Bug 4      → age is now int, so age + 5 works fine
  Bug 5      → Fix format spec: {score:.0f}
"""

print("\n─── Q3 Fixed Code ───")

# Fixed code:
name = input("Name: ")
age = int(input("Age: "))          # Fix 1 & 2: cast to int for comparison

if age >= 18:
    status = "Adult"
else:
    status = "Minor"

print(f"{name} is {age} years old and is a {status}")   # Fix 3: use variable name
print(f"In 5 years: {age + 5}")                          # Fix 4: works now (int + int)

score = 85.5
print(f"Score: {score:.0f}")                             # Fix 5: valid float format spec
