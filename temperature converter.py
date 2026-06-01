print("Temperature Converter")
print("1. Celsius")
print("2. Fahrenheit")
print("3. Kelvin")

choice = int(input("Enter the scale of the given temperature (1/2/3): "))
temp = float(input("Enter the temperature value: "))

if choice == 1:  # Celsius
    fahrenheit = (temp * 9/5) + 32
    kelvin = temp + 273.15
    print(f"Fahrenheit: {fahrenheit:.2f} °F")
    print(f"Kelvin: {kelvin:.2f} K")

elif choice == 2:  # Fahrenheit
    celsius = (temp - 32) * 5/9
    kelvin = celsius + 273.15
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Kelvin: {kelvin:.2f} K")

elif choice == 3:  # Kelvin3
    celsius = temp - 273.15
    fahrenheit = (celsius * 9/5) + 32
    print(f"Celsius: {celsius:.2f} °C")
    print(f"Fahrenheit: {fahrenheit:.2f} °F")

else:
    print("Invalid choice!")