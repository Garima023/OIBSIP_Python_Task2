# Task 2 - BMI Calculator (OIBSIP Internship)

This project is part of my *Oasis Infobyte Internship (OIBSIP)*.  
In this task, I created a *BMI (Body Mass Index) Calculator* using *Python*.

---

## Project Description
The program calculates the *BMI of a person* based on their *weight* (in kilograms) and *height* (in meters).  
It then categorizes the person as *Severely Underweight, Underweight, Normal, Overweight, or Obese* according to the BMI value.

---

## Features
- User inputs *weight (kg)* and *height (m)*  
- Program calculates *BMI = weight / (height²)*  
- Categorizes BMI into:  
  - Severely Underweight (BMI < 16)  
  - Underweight (16 ≤ BMI < 18.5)  
  - Normal weight (18.5 ≤ BMI < 24.9)  
  - Overweight (25 ≤ BMI < 29.9)  
  - Obese (BMI ≥ 30)  
- Displays BMI value (rounded to 2 decimal places) with category.

---

## Code Example
```python
# BMI Calculator - Task 2 (OIBSIP Internship)

weight = float(input("Enter your weight in Kg: "))
height = float(input("Enter your height in meters: "))

BMI = weight / (height ** 2)

print(f"\nYour BMI is: {BMI:.2f}")

if BMI < 16:
    print("Category: Severely Underweight")
elif 16 <= BMI < 18.5:
    print("Category: Underweight")
elif 18.5 <= BMI < 24.9:
    print("Category: Normal weight")
elif 25 <= BMI < 29.9:
    print("Category: Overweight")
else:
    print("Category: Obese")
