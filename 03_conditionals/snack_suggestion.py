# A local cafe wants a program that suggests a snack.
# If a customer asks for cookies or samosa, it confirms the order.ordOtherwise, it says it's not available.set
#     Task:
# - Take snack input
# - If it's "cookies" or "samosa", confirm the order
# - Else, show unavailability

snack_input = input("Enter your preferred snack: ").lower()
# print(f"user said: {snack_input}")
if snack_input == "cookies" or snack_input == "samosa":
    print(f"Great Choice! We'll serve you {snack_input.capitalize()}")
else:
    print(f"Sorry, We do not serve {snack_input}")
    