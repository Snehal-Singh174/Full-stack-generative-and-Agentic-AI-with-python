class Chai:
    temperature = "hot"
    strength = "Strong"

cutting = Chai()
# print(cutting.temperature)

cutting.temperature = "mild"
cutting.cup = "small"
print("After changing", cutting.temperature)
print("cup size is ", cutting.cup)
print("Direct look into the class", Chai.temperature)
 
# After changing mild
# Direct look into the class hot

del cutting.temperature
del cutting.cup
print(cutting.temperature) # hot -> attribute shadowing
print(cutting.cup)
# Traceback (most recent call last):
#   File "/Users/snehalsingh/Documents/python/10_oop/03_attribute_shadowing.py", line 20, in <module>
#     print(cutting.cup)
#           ^^^^^^^^^^^
# AttributeError: 'Chai' object has no attribute 'cup'

