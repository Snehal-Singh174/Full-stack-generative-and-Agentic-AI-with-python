class Chai:
    origin = "India" #properties

print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)

#creating objects from class chai

masala = Chai() # this create a new refrence for the class object in memory
print(f"Masala Origin: {masala.origin}")
print(f"Masala is Hot: {masala.is_hot}")

masala.is_hot = False
print("Class: ", Chai.is_hot)
print(f"Masala is Hot: {masala.is_hot}")
masala.flavor = "Masala"
print(masala.flavor)

