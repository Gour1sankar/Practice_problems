SCHOOL_NAME = "New School Of Learning"
CLASS_NAME = "Class XI"
TOTAL_SUBJECT_MARKS = 50
TOTAL_MARKS = TOTAL_SUBJECT_MARKS * 3
NUMBER_STUDENTS = 3

# 🔹 Global totals for average
total_phys = 0
total_chem = 0
total_math = 0

def process_student(student_no):
    global total_phys, total_chem, total_math

    student = input(f"\nEnter name of student {student_no}: ")
    phys = int(input(f"Enter Physics marks out of 50 for student {student_no}: "))
    chem = int(input(f"Enter Chemistry marks out of 50 for student {student_no}: "))
    math = int(input(f"Enter Mathematics marks out of 50 for student {student_no}: "))

    total = phys + chem + math

    # 🔹 Add to totals
    total_phys += phys
    total_chem += chem
    total_math += math

    phys_perc = round((phys / TOTAL_SUBJECT_MARKS) * 100, 2)
    chem_perc = round((chem / TOTAL_SUBJECT_MARKS) * 100, 2)
    math_perc = round((math / TOTAL_SUBJECT_MARKS) * 100, 2)
    total_perc = round((total / TOTAL_MARKS) * 100, 2)

    print(f"\n{SCHOOL_NAME} – {CLASS_NAME} – {student}")
    print("-" * 72)
    print(f"| {'Subject':^12} | {'Total Marks':^12} | {'Marks Obtained':^15} | {'Percentage':^10} |")
    print("-" * 72)

    print(f"| {'Physics':^12} | {TOTAL_SUBJECT_MARKS:^12} | {phys:^15} | {phys_perc:^10} |")
    print(f"| {'Chemistry':^12} | {TOTAL_SUBJECT_MARKS:^12} | {chem:^15} | {chem_perc:^10} |")
    print(f"| {'Mathematics':^12} | {TOTAL_SUBJECT_MARKS:^12} | {math:^15} | {math_perc:^10} |")

    print("-" * 72)
    print(f"| {'Total':^12} | {TOTAL_MARKS:^12} | {total:^15} | {total_perc:^10} |")
    print("-" * 72)


# 🔁 Run for students
for i in range(1, NUMBER_STUDENTS + 1):
    process_student(i)

# 🔹 Calculate averages
avg_phys = total_phys / NUMBER_STUDENTS
avg_chem = total_chem / NUMBER_STUDENTS
avg_math = total_math / NUMBER_STUDENTS

phys_perc = (avg_phys / TOTAL_SUBJECT_MARKS) * 100
chem_perc = (avg_chem / TOTAL_SUBJECT_MARKS) * 100
math_perc = (avg_math / TOTAL_SUBJECT_MARKS) * 100

overall_percentage = ((total_phys + total_chem + total_math) / (NUMBER_STUDENTS * TOTAL_MARKS)) * 100

# 🔹 Print averages
print("\nClass Average And Percentage for Each Subject:")
print(f"Physics Average is {avg_phys:.2f} and Percentage is {phys_perc:.2f}%")
print(f"Chemistry Average is {avg_chem:.2f} and Percentage is {chem_perc:.2f}%")
print(f"Mathematics Average is {avg_math:.2f} and Percentage is {math_perc:.2f}%")

print(f"\nOverall Percentage: {overall_percentage:.2f}%")