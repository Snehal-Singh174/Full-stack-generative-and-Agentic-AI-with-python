# You're building a ticket infor system for a railway app.
# Based on seat type, show its features.
# Task:
# - Input: "sleeper", "AC", "general", "luxury"
# - Match using `match-case`
# - Unknown -> show: "Invalid seat type"

seat_type = input("Enter seat type (sleeper/AC/general/luxury): ").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - No AC, beds available")
    case "ac":
        print("AC - AC, comfy ride")
    case "general":
        print("General - cheapest option, no reservation")
    case "luxury":
        print("Luxury - Premium seats with meals")
    case _:
        print("Invalid seat type")

