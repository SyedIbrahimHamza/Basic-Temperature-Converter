while True:
    print("==Welcome to my Basic Temperature Converter==")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ")

    while choice not in ["1", "2","3"]:
        print("Invalid! Please enter 1/2/3")
        choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        celsius = float(input("Enter Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}°C = {fahrenheit:.2f}°F")

    elif choice == "2":
        fahrenheit = float(input("Enter Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit}°F = {celsius:.2f}°C")
    elif choice =="3":
        print("Thanks for using Goodbye...")
        break
