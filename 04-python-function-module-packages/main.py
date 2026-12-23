import claculator

print(claculator.add(10, 20))
print(claculator.subtract(10, 20))
print(claculator.multiply(10, 20))
print(claculator.divide(10, 20))


# Method 1 - Import the entire module
import math
print(math.sqrt(25))

# Method 2 - Import specific function
from math import sqrt
print(sqrt(25))

# Method 3 - import multiple functions

from math import sqrt, factorial, pow
print(sqrt(25))
print(factorial(5))
print(pow(2, 3))

# Method 4 - Import using an alias

import math as m

print(m.sqrt(25))
print(m.pi)

# from math import *

# Built In Python Modules

# 1. Math
# 2. Random
# 3. Datetime