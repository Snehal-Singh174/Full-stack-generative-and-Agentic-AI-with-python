# You want to simulate tea heating.
# It starts at 40 degree celcius and boils at 100 degree celcius.
# Task:
# - Use a `while` loop
# - Increase temperature by 15 until it reaches or exceeds 100.
# - Print each temperature step.

temp = 40
while temp < 100:
    temp += 15
    print(f"Current temperature: {temp}")

print(f"Tea is ready to boil")