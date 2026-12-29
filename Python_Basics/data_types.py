# ==========================================
# PYTHON DATA TYPES - LEARNING PROJECT
# ==========================================

# 1. String Data Type
student_name = "Lakhan Sanap"
course_name = "Python Programming"
college_name = "Gurukul polytechnic Nandgaon"

# 2. Integer Data Type
student_age = 18
roll_number = 45
total_subjects = 6

# 3. Float Data Type
percentage = 85.75
height = 5.8
monthly_fees = 2500.50

# 4. Boolean Data Type
is_student = True
is_graduated = False
has_certificate = True

# 5. List Data Type
subjects = ["Python", "Java", "C", "HTML", "CSS", "JavaScript"]

# 6. Tuple Data Type
colors = ("Red", "Green", "Blue")

# 7. Set Data Type
numbers = {10, 20, 30, 40, 50}

# 8. Dictionary Data Type
student_details = {
    "name": student_name,
    "age": student_age,
    "roll_number": roll_number,
    "college": college_name
}

# 9. Display Student Information
print("\n========== STUDENT INFORMATION ==========")

print("Student Name:", student_name)
print("Age:", student_age)
print("Roll Number:", roll_number)
print("Course:", course_name)
print("College:", college_name)

# 10. Display String Details
print("\n========== STRING DATA TYPE ==========")

print("Student Name:", student_name)
print("Course Name:", course_name)
print("College Name:", college_name)
print("Type:", type(student_name))

# 11. Display Integer Details
print("\n========== INTEGER DATA TYPE ==========")

print("Student Age:", student_age)
print("Roll Number:", roll_number)
print("Total Subjects:", total_subjects)
print("Type:", type(student_age))

# 12. Display Float Details
print("\n========== FLOAT DATA TYPE ==========")

print("Percentage:", percentage, "%")
print("Height:", height, "feet")
print("Monthly Fees: Rs.", monthly_fees)
print("Type:", type(percentage))

# 13. Display Boolean Details
print("\n========== BOOLEAN DATA TYPE ==========")

print("Is Student:", is_student)
print("Graduated:", is_graduated)
print("Certificate Available:", has_certificate)
print("Type:", type(is_student))

# 14. Display List Details
print("\n========== LIST DATA TYPE ==========")

print("Subjects:", subjects)
print("First Subject:", subjects[0])
print("Total Subjects:", len(subjects))
print("Type:", type(subjects))

# 15. Display Tuple Details
print("\n========== TUPLE DATA TYPE ==========")

print("Colors:", colors)
print("First Color:", colors[0])
print("Type:", type(colors))

# 16. Display Set Details
print("\n========== SET DATA TYPE ==========")

print("Numbers:", numbers)
print("Total Numbers:", len(numbers))
print("Type:", type(numbers))

# 17. Display Dictionary Details
print("\n========== DICTIONARY DATA TYPE ==========")

print("Student Details:", student_details)
print("Name:", student_details["name"])
print("Age:", student_details["age"])
print("Type:", type(student_details))

# 18. Final Message
print("\n========== PROJECT COMPLETED ==========")

print("Student Name:", student_name)
print("Learning Topic: Python Data Types")
print("Keep Learning Python!")