# ============================================================
#   CLASS 1 — HOMEWORK QUESTIONS
#   Python Foundations
#   Total Questions: 10
# ============================================================
#   Instructions:
#     - Write your answer below each question.
#     - Do NOT delete the question comments.
#     - Run your code after each question to test it.
#     - Use only what was covered in Class 1.
# ============================================================


# ─────────────────────────────────────────────
# QUESTION 1 — Variables & print()
# ─────────────────────────────────────────────
# Create three variables:
#   - your_name  → your full name (string)
#   - your_age   → your age (integer)
#   - your_city  → the city you live in (string)
#
# Then print the following sentence using those variables:
#   "My name is Ali, I am 20 years old and I live in Karachi."
#
# (Replace Ali, 20, and Karachi with your own variable values.)

# Write your code below:
your_name="Huda"
your_age=27
your_city="karachi"
print("My Name is ",your_name,"My age is ",your_age,"I Live in City ",your_city)



# ─────────────────────────────────────────────
# QUESTION 2 — Arithmetic Operations
# ─────────────────────────────────────────────
# A shopkeeper sells 3 items:
#   - Rice bag    → Rs. 350
#   - Cooking oil → Rs. 480
#   - Sugar bag   → Rs. 120
#
# Write a program that:
#   1. Stores each price in a variable.
#   2. Calculates the total cost.
#   3. Calculates a 10% discount on the total.
#   4. Calculates the final price after the discount.
#   5. Prints the total, discount amount, and final price.

# Write your code below:
Rice_bag=350
Cooking_oil=480
Sugar_bag=120
Total_Cost=Rice_bag+Cooking_oil+Sugar_bag
print()
print("Total cost of Suger,Rice and Cooking oil is",Total_Cost)
Discount=Total_Cost/10
print("Discount is ",Discount)
Final_Price=Total_Cost-Discount
print("Final Price Is ",Final_Price)





# ─────────────────────────────────────────────
# QUESTION 3 — Type Conversion & Input
# ─────────────────────────────────────────────
# Write a program that:
#   1. Asks the user to enter their birth year.
#   2. Calculates their approximate age (use current year = 2024).
#   3. Prints: "You are approximately X years old."
#
# Remember: input() returns a string — convert it to int first!

# Write your code below:
x=int(input("Enter your Birth year: "))
year=2024-x
print("your Current Age is ", year)




# ─────────────────────────────────────────────
# QUESTION 4 — if / elif / else
# ─────────────────────────────────────────────
# Write a program that asks the user to enter the current temperature
# (in Celsius) and then prints a clothing suggestion:
#
#   temperature > 35  → "It's very hot! Wear light clothes."
#   temperature 25-35 → "It's warm. A t-shirt is fine."
#   temperature 15-24 → "It's a bit cool. Consider a jacket."
#   temperature < 15  → "It's cold! Wear a warm coat."

# Write your code below:
Temp=int(input("Enter Temperature: "))
if Temp > 35 :
    print("It's very hot! Wear light clothes.",Temp)
elif Temp>25:
    print("It's a bit cool. Consider a jacket.",Temp)

elif Temp<15:
    print("It's cold! Wear a warm coat.",Temp)




# ─────────────────────────────────────────────
# QUESTION 5 — if / elif / else (Grade Calculator)
# ─────────────────────────────────────────────
# Write a program that:
#   1. Asks the user to enter marks out of 100.
#   2. Prints the grade based on these rules:
#        90 – 100  → Grade A  (Excellent)
#        75 –  89  → Grade B  (Good)
#        60 –  74  → Grade C  (Average)
#        50 –  59  → Grade D  (Below Average)
#         0 –  49  → Grade F  (Fail)
#   3. Also print "Congratulations!" if the student passed (marks >= 50).
#      Print "Better luck next time." if the student failed.

# Write your code below:
marks=int(input("Enter Marks Out of 100: "))
if 90 <= marks <= 100:
    print("Grade A (Excellent)")
    print("Congatulations!")
elif 75 <= marks <= 89:
    print("Grade B (Good)")
    print("Congatulations!")
elif 60 <= marks <= 74:
    print("Grade C (Average)")
    print("Congatulations!")
elif 50 <= marks <= 59:
    print("Grade D (Below Average)")
    print("Congatulations!")
elif 0 <= marks <= 49:
    print("Grade F (Fail) Better luck next Time")
else:
    print("Types Again")




# ─────────────────────────────────────────────
# QUESTION 6 — for Loop
# ─────────────────────────────────────────────
# Write a program that prints the multiplication table
# for any number entered by the user.
#
# Example output (if user enters 7):
#   7 x 1  =  7
#   7 x 2  = 14
#   7 x 3  = 21
#   ...
#   7 x 10 = 70

# Write your code below:
num = int(input("Enter a number: "))

print(f"\nMultiplication Table of {num}:\n")

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")



# ─────────────────────────────────────────────
# QUESTION 7 — for Loop + List
# ─────────────────────────────────────────────
# You are given this list of exam scores:
#   scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
#
# Write a program that loops through the list and:
#   1. Prints each score.
#   2. Prints "Pass" next to the score if it is >= 50.
#      Prints "Fail" next to the score if it is < 50.
#
# Example output:
#   72 → Pass
#   88 → Pass
#   45 → Fail
#   ...

# Write your code below:
scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
for scores in scores:
    if scores>=50:
        print("Pass",scores)
    elif scores<=50:
        print("Fail",scores)

scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]




# ─────────────────────────────────────────────
# QUESTION 8 — while Loop
# ─────────────────────────────────────────────
# Write a number guessing game:
#   1. Set a secret number (you choose it, e.g. 7).
#   2. Ask the user to guess the number.
#   3. Keep asking until they guess correctly.
#   4. Each wrong guess should print one of these hints:
#        "Too high! Try again." — if their guess is too big
#        "Too low! Try again."  — if their guess is too small
#   5. When they get it right, print:
#        "Correct! You got it in X tries."
#      (where X is how many attempts they made)

# Write your code below:
secret_number = 7
tri = 0

while True:
    guess = int(input("Guess the number: "))
    tri += 1

    if guess > secret_number:
        print("Too high! Try again.")
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print(f"Correct! You got it in {tri} tries.")
        break



# ─────────────────────────────────────────────
# QUESTION 9 — Functions
# ─────────────────────────────────────────────
# Write the following two functions and then call both of them:
#
# Function 1: is_even(number)
#   - Takes one number as input.
#   - Returns True if the number is even, False if it is odd.
#
# Function 2: celsius_to_fahrenheit(celsius)
#   - Takes a temperature in Celsius.
#   - Returns the temperature in Fahrenheit.
#   - Formula: F = (C × 9/5) + 32
#
# After defining both functions:
#   - Ask the user to enter a number and print whether it is even or odd.
#   - Ask the user to enter a Celsius temperature and print the Fahrenheit value.

# Write your code below:
def is_even(number):
    return number % 2 == 0
number = int(input("Enter a number: "))
if is_even(number):
    print("True")
else:
    print("False")

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
celsius = float(input("Enter a temperature in Celsius: "))
fahrenheit = celsius_to_fahrenheit(celsius)
print("Temperature in Fahrenheit:", fahrenheit)




# ─────────────────────────────────────────────
# QUESTION 10 — Lists + Functions (Putting it all together)
# ─────────────────────────────────────────────
# Write a function called analyse_scores(scores) that:
#   - Takes a list of numbers (scores) as input.
#   - Calculates and RETURNS a dictionary with:
#       "highest"  → the highest score
#       "lowest"   → the lowest score
#       "average"  → the average score (rounded to 2 decimal places)
#       "passed"   → count of scores that are >= 50
#       "failed"   → count of scores that are < 50
#
# Then call the function with this list:
#   scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
#
# Print each result clearly. Example output:
#   Highest Score : 95
#   Lowest Score  : 40
#   Average Score : 70.7
#   Passed        : 8
#   Failed        : 2

# Write your code below:

def analyse_scores(scores):
    highest = max(scores)
    lowest = min(scores)
    average = round(sum(scores) / len(scores), 2)
    passed = sum(1 for score in scores if score >= 50)
    failed = sum(1 for score in scores if score < 50)

    return {
        "highest": highest,
        "lowest": lowest,
        "average": average,
        "passed": passed,
        "failed": failed
    }
scores = [75, 48, 90, 32, 67, 50]
result = analyse_scores(scores)
print(result)


# ============================================================
#   END OF CLASS 1 HOMEWORK
#   Submit your completed file to your instructor.
# ============================================================