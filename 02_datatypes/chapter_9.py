essential_spices = {"cardamom", "ginger", "cinnamon"}
optional_spices = {"cloves", "ginger", "black pepper"}

all_spices = essential_spices | optional_spices
print(f"All spices: {all_spices}")

common_spices = essential_spices & optional_spices
print(f"Common Spices: {common_spices}")

only_in_essentials = essential_spices - optional_spices
print(f"Only in essential spices: {only_in_essentials}")

print(f"Is 'cloves' in optional spices? {'cloves' in optional_spices}")