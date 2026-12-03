# Interactive Calculator and Unit Converter

# Conversion factors
KM_TO_MILES = 0.621371
KG_TO_POUNDS = 2.20462


# Function to read valid numerical input
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * KM_TO_MILES


def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


def kg_to_pounds(kg):
    return kg * KG_TO_POUNDS


# Currency conversion function
def currency_converter(amount, rate):
    return amount * rate


# Main program
def main():

    while True:

        print("\n====================================")
        print("   INTERACTIVE CALCULATOR")
        print("====================================")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometres to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Kilograms to Pounds")
        print("8. Currency Conversion")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "9":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        elif choice in ["1", "2", "3", "4"]:

            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(num1, num2))

            elif choice == "2":
                print("Result:", subtract(num1, num2))

            elif choice == "3":
                print("Result:", multiply(num1, num2))

            elif choice == "4":
                print("Result:", divide(num1, num2))

        elif choice == "5":

            km = read_number("Enter distance in kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "6":

            celsius = read_number("Enter temperature in Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        elif choice == "7":

            kg = read_number("Enter weight in kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "8":

            amount = read_number("Enter amount: ")
            rate = read_number("Enter exchange rate: ")

            print("Converted amount:", currency_converter(amount, rate))

        else:
            print("Invalid choice! Please select between 1 and 9.")


# Program execution
if __name__ == "__main__":
    main()
