
while True:
    try:
        num_students = int(input("How many students? "))
        if 3 <= num_students <= 10:
            break
        else:
            print("Please enter a number between 3 and 10.")
    except ValueError:
        print("Invalid input, please enter an integer.")

students = []

for i in range(1, num_students + 1):
    name = input(f"Student {i} name: ").strip()

   
    while True:
        try:
            score = int(input(f"{name}'s score: "))
            if 0 <= score <= 100:
                break
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid input, please enter an integer.")


    if 85 <= score <= 100:
        grade = "HD"
    elif 75 <= score <= 84:
        grade = "D"
    elif 65 <= score <= 74:
        grade = "C"
    elif 50 <= score <= 64:
        grade = "P"
    else:
        grade = "F"

    students.append((name, score, grade))


print("\nResults:")
for name, score, grade in students:
    print(f"{name}: {score} ({grade})")


avg = sum(s[1] for s in students) / num_students

highest_student = max(students, key=lambda x: x[1])
lowest_student = min(students, key=lambda x: x[1])

print(f"\nAverage score: {avg:.2f}")
print(f"Highest: {highest_student[0]} ({highest_student[1]})")
print(f"Lowest: {lowest_student[0]} ({lowest_student[1]})")
