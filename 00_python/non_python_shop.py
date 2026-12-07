class Chai:
    # class is initialized with the attributes of the class
    def __init__(self, sweetness, milk_level):
        self.sweetness = sweetness
        self.milk_level = milk_level

    def sip(self):
        print("Sipping the chai")

    def add_sugar(self, amount):
        print("Adding sugar to the chai")

my_chai = Chai(sweetness=3, milk_level=2)
my_chai.add_sugar(3)