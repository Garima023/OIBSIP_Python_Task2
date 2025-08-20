weight = float(input("Enter your Weight in Kg: "))
height = float(input("Enter your Height in metres: "))

height_in_metres = height / 100
BMI = weight / (height_in_metres**2)
print(BMI)

if (BMI < 16):
    print("You are Underweight") , BMI

elif (BMI >= 16 and BMI < 18.5):
    print("You are Overweight") , BMI

elif (BMI >=18.5 and BMI < 24):
    print("You are Healthy") , BMI

elif (BMI >= 25 and BMI < 30):
    print("You are Overweight") , BMI

elif(BMI >= 30):
    print("You are Underweight") , BMI