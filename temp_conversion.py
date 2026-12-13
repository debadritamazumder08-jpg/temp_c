def temperature_converter():
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose conversion: ")
    value = float(input("Enter temperature: "))

    if choice == "1":
        result = (value * 9/5) + 32
        print(f"Temperature: {result:.2f} Fahrenheit")

    elif choice == "2":
        result = (value - 32) * 5/9
        print(f"Temperature: {result:.2f} Celsius")

    else:
        print("Invalid choice")


def distance_converter():
    print("\n1. Kilometres to Metres")
    print("2. Metres to Kilometres")

    choice = input("Choose conversion: ")
    value = float(input("Enter distance: "))

    if choice == "1":
        print("Distance:", value * 1000, "metres")

    elif choice == "2":
        print("Distance:", value / 1000, "kilometres")

    else:
        print("Invalid choice")


def frequency_converter():
    print("\n1. Hertz to Kilohertz")
    print("2. Kilohertz to Hertz")

    choice = input("Choose conversion: ")
    value = float(input("Enter frequency: "))

    if choice == "1":
        print("Frequency:", value / 1000, "kHz")

    elif choice == "2":
        print("Frequency:", value * 1000, "Hz")

    else:
        print("Invalid choice")


while True:
    print("\n===== ENGINEERING UNIT CONVERTER =====")
    print("1. Temperature")
    print("2. Distance")
    print("3. Frequency")
    print("4. Exit")

    option = input("Enter your choice: ")

    try:
        if option == "1":
            temperature_converter()

        elif option == "2":
            distance_converter()

        elif option == "3":
            frequency_converter()

        elif option == "4":
            print("Thank you for using the converter!")
            break

        else:
            print("Invalid option")

    except ValueError:
        print("Please enter a valid numerical value.")