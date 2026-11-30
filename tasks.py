import random

#day -2 :Build a tip calculator that validates the bill and percentage.

# def tip_calculator():
#     try:
#         bill = float(input("Enter the bill amount: "))
#         tip_percentage = float(input("Enter tip percentage: "))

#         # Validate bill
#         if bill <= 0:
#             print("Error: Bill amount must be greater than 0.")
#             return

#         # Validate tip percentage
#         if tip_percentage < 0 or tip_percentage > 100:
#             print("Error: Tip percentage must be between 0 and 100.")
#             return

#         tip = bill * (tip_percentage / 100)
#         total = bill + tip

#         print(f"Bill Amount: ₹{bill:.2f}")
#         print(f"Tip Amount: ₹{tip:.2f}")
#         print(f"Total Amount: ₹{total:.2f}")

#     except ValueError:
#         print("Error: Please enter valid numbers.")


# tip_calculator()



#day-3:Solve FizzBuzz and a number-guessing exercise.
# random_number = random.randint(1,100)
# print("Random number:", random_number)

# if random_number % 3 == 0 and random_number % 5 == 0:
#     print("FizzBuzz")

# elif random_number % 3 == 0:
#     print("Fizz")

# elif random_number % 5 == 0:
#     print("Buzz")

# else:
#     print("Not Fizz, Buzz, or FizzBuzz")


#day-4: Refactor the tip calculator and add three focused examples.

def get_bill():
    bill = float(input("Enter bill amount: "))

    if bill <= 0:
        print("Bill must be greater than 0.")
        return None

    return bill


def get_tip_percentage():
    tip_percentage = float(input("Enter tip percentage: "))

    if tip_percentage < 0 or tip_percentage > 100:
        print("Tip percentage must be between 0 and 100.")
        return None

    return tip_percentage


def calculate_tip(bill, tip_percentage):
    return bill * tip_percentage / 100


def tip_calculator():
    bill = get_bill()

    if bill is None:
        return

    tip_percentage = get_tip_percentage()

    if tip_percentage is None:
        return

    tip = calculate_tip(bill, tip_percentage)
    total = bill + tip

    print("Bill:", bill)
    print("Tip:", tip)
    print("Total:", total)


tip_calculator()

#example 1
bill = 1000
tip_percentage = 10

tip = bill * tip_percentage / 100
total = bill + tip

print("Tip:", tip)
print("Total:", total)

#example 2
bill = -500

if bill <= 0:
    print("Invalid bill amount")
else:
    print("Valid bill amount")

#example 3
tip_percentage = 120

if tip_percentage < 0 or tip_percentage > 100:
    print("Invalid tip percentage")
else:
    print("Valid tip percentage")


