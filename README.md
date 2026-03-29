# mystery_module

`mystery_module.py` provides a small utility for solving quadratic equations of the form:

\[
ax^2 + bx + c = 0
\]

It focuses on **real-number roots** only.

## Main Function

### `fn_x(a, b, c)`

Computes the roots using the discriminant:

\[
d = b^2 - 4ac
\]

Current behavior:

- Returns `None` when `d < 0` (no real roots).
- Returns a tuple `(x1, x2)` when `d >= 0`.
- Uses the quadratic formula:
  - `x1 = (-b + sqrt(d)) / (2a)`
  - `x2 = (-b - sqrt(d)) / (2a)`

## How to Use

1. Import the function from the module.
2. Pass numeric values for `a`, `b`, and `c`.
3. Check whether the result is `None` before unpacking roots.

## Short Example

```python
from mystery_module import fn_x

result = fn_x(1, -3, 2)  # x^2 - 3x + 2 = 0

if result is None:
    print("No real roots")
else:
    x1, x2 = result
    print(f"Roots: {x1}, {x2}")
```

Expected output:

```text
Roots: 2.0, 1.0
```

## Notes

- The function does not compute complex roots for `d < 0`.
- If `a == 0`, division by zero can occur because the formula divides by `2a`.
