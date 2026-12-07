# A tea stall offers different prices for different cup sizes.
# Write a program that calculates the price based on size.
#     Task:
#     - Input: "small", "medium", "large"
#     - Small -> 10, Medium -> 15, Large -> 20
#     - If invalid: show "Unknown cup size"

cup_size = input("Choose your cup size (small/medium/large) ").lower()
if cup_size == "small":
    price = 10
    print(f"Price is {price} rupees")
elif cup_size == "medium":
    price = 15
    print(f"Price is {price} rupees")
elif cup_size == "large":
    price = 20
    print(f"Price is {price} rupees")
else:
    print(f"Unknown cup size")
