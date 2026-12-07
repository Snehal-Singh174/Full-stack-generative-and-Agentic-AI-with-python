class Chaicup:
    size = 150 #ml

    def describe(self): #self is is reference to any variable defined inside the class
        return f"A {self.size}ml chai cup"
    
cup = Chaicup()
print(cup.describe())
# print(Chaicup.describe())
# Traceback (most recent call last):
#   File "/Users/snehalsingh/Documents/python/10_oop/04_self_args.py", line 9, in <module>
#     print(Chaicup.describe())
#           ~~~~~~~~~~~~~~~~^^
# TypeError: Chaicup.describe() missing 1 required positional argument: 'self'
print(Chaicup.describe(cup))

cup_two = Chaicup()
cup_two.size = 100
print(Chaicup.describe(cup_two))