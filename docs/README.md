# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a

## Python example

Run this from the repository root with Python 3. The modules on `main`
provide `area` and `perimeter` for circles and squares.

```python
import circle
import square

radius = 3
side = 3

print(round(circle.area(radius), 2))       # 28.27
print(round(circle.perimeter(radius), 2))  # 18.85
print(square.area(side))                   # 9
print(square.perimeter(side))              # 12
```
