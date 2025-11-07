
unit = input("Is this temperature in Celsius or Fahrenheit (C/F): ")
temp = float(input("Enter the Temperature: "))

if unit == "C".lower():
    temp =round((9 * temp) / 5 +32,1)
    print(F"The Temperature in Fahrenheit is: {temp}°F")

elif unit == "F".lower():
    temp =round((temp - 32) * 5 / 9 ,1)
    print(F"The Temperature in Celsius is: {temp}°C")
else:
    print(f"'{unit}' is an invalid unit of measurement")