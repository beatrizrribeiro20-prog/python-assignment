# Student Grade Calculator

# Variables (different types)
student_name = "Beatriz"  # string
age = 20  # int
grade = 0.0  # float
is_student = True  # bool

# List of grades (sequence)
grades = []

# Function to calculate average
def calculate_average(grades_list):
    return sum(grades_list) / len(grades_list)

# Function to check pass or fail
def check_pass(avg):
    if avg >= 60:
        return "Pass"
    else:
        return "Fail"

print(f"Welcome {student_name}! Let's calculate your grades.\n")

# Loop to enter grades
for i in range(3):
    try:
        user_input = float(input(f"Enter grade {i+1}: "))
        grades.append(user_input)
    except:
        print("Invalid input! Please enter a number.")
        exit()

# Calculate average
average = calculate_average(grades)

# Condition
result = check_pass(average)

# Final output
print(f"\nStudent: {student_name}")
print(f"Grades: {grades}")
print(f"Average: {average:.2f}")
print(f"Result: {result}")