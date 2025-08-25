def bmi_calculator():
    while True:
        try:
            weight = float(input("Enter weight in kg:"))
            height_cm = float(input("Enter Height in cm:"))
            height = height_cm / 100 #convert into meter

            bmi = weight / (height ** 2)

            if bmi < 18.5:
                category = "underweight"
            elif 18.5 <= bmi < 25:
                category = "Normal Weight"
            elif 25< bmi <30:
                category = "Overweight"
            else:
                category = "Obese"

            print(f"\nYour BMI is {round(bmi,2)}({category})\n")

        except ValueError:
            print("Please enter valid number.")

        again = input("do you want to calculate again? (y/n):").lower()
        if again != 'y':

            print("GoodBye! Stay Healthy")
        break
bmi_calculator()

    