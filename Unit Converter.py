def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def kilometers_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def miles_to_kilometers(miles):
    return miles / 0.621371

def pounds_to_kg(lb):
    return lb / 2.20462

conversions = {
    1: ("Celsius to Fahrenheit", celsius_to_fahrenheit, "°C", "°F"),
    2: ("Fahrenheit to Celsius", fahrenheit_to_celsius, "°F", "°C"),
    3: ("Kilometers to Miles", kilometers_to_miles, "km", "mi"),
    4: ("Miles to Kilometers", miles_to_kilometers, "mi", "km"),
    5: ("Kilograms to Pounds", kg_to_pounds, "kg", "lb"),
    6: ("Pounds to Kilograms", pounds_to_kg, "lb", "kg"),
}

def unit_converter():
    while True:
        print("\n🔁 Unit Converter Menu:")
        for key, (name, _, from_unit, to_unit) in conversions.items():
            print(f"{key}. {name} ({from_unit} → {to_unit})")
        print("7. Exit")

        try:
            choice = int(input("Select a conversion (1-7): "))
            if choice == 7:
                print("Exiting the Unit Converter. Goodbye!")
                break
            elif choice in conversions:
                label, func, from_unit, to_unit = conversions[choice]
                value = float(input(f"Enter value in {from_unit}: "))
                result = func(value)
                print(f"{value:.2f} {from_unit} = {result:.2f} {to_unit}\n")
            else:
                print("Invalid choice. Please select a valid option.\n")
        except ValueError:
            print("⚠ Please enter a valid number.\n")

# Run the program
unit_converter()