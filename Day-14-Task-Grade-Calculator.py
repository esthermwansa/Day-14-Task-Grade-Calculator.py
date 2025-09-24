# grade_calculator.py

# Function to calculate grade based on mark
def calculate_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    elif mark >= 50:
        return "E"
    else:
        return "F"

# Students and their marks
students = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [95, 82, 67, 74, 89]

# Loop through students and print their grades
for i in range(len(students)):
    name = students[i]
    mark = marks[i]
    grade = calculate_grade(mark)
    print(f"{name}: {mark} – Grade {grade}")
