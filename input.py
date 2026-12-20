# user = input("Enter your name")
# city = input("Enter your city")

# print(f"My name is {user} and {city}")

# width = int(input("Enter your width: "))
# height = int(input("Enter your height: "))

# width = float(input("Enter your width: "))
# height = float(input("Enter your height: "))

# area = width * height
# print("Area of a rectangle:", area)



try:
    width = float(input("Enter your width: "))
    height = float(input("Enter your height: "))

except ValueError:
    print("Please enter a valid number!")

area = width * height
print("Area of a rectangle:", area)