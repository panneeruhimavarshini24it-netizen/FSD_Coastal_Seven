print("WELCOME TO MY PYTHON PROGRAM")
name = input("Enter your name:")
age = int(input("Enter your age:"))
city = input("Enter your city:")
college = input("Enter your college:")
skill = input("Enter your skill:")
print("\n" + "="*40)
print("    PERSONAL INTRODUCTION")
print("=" *40)
print(f"Name : {name}")
print(f"Age : {age}")
print(f"City : {city}")
print(f"College : {college}")
print(f"Skill : {skill}")
print("="*40)

print("\nWELCOME TO UNIT CONVERTER")
print("1.KM to Miles")
print("2.Miles to KM")
print("3.Celsius to Fahrenheit")
print("4.Fahrenheit to Celsius")
print("5.INR to USD")
choice = int(input("Select an option:"))
if choice == 1:
    KM = float(input("Enter kilometers:"))
    result = KM * 0.621371
    print(f"miles: {result:.2f}")
elif choice == 2:
    Miles = float(input("Enter miles:"))
    result = Miles * 1.60934
    print(f"kilometers: {result:.2f}")
elif choice == 3:
    Celsius = float(input("Enter celsius:"))
    result = (Celsius * 9/5) + 32
    print(f"Fahrenheit: {result:.2f}")
elif choice == 4:
    Fahrenheit = float(input("Enter fahrenheit:"))
    result = (Fahrenheit - 32) * 5/9
    print(f"Celsius: {result:.2f}")
elif choice == 5:
    inr = float(input("Enter amount in INR:"))
    exchange_rate = 90
    result = inr / exchange_rate
    print(f"USD: ${result:.2f}")
else:
    print("Invalid Choice:")
    print("\n Thank you for using this program!")