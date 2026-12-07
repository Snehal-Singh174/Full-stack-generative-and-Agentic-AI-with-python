import sys
from fractions import Fraction
from decimal import Decimal as d

ideal_temp = 95.5
current_temp = 95.4999999999

print(f"Ideal temp: {ideal_temp}")
print(f"Current temp: {current_temp}")
print(F"Difference: {ideal_temp - current_temp}")
print(sys.float_info)