name = input("Enter student name: ")
marks = []
for i in range(1, 6):
    mark = float(input(f"Enter marks for Subject {i}: "))
    marks.append(mark)
total = sum(marks)
average = total / len(marks)
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"     
print("\n--- Student Report ---")
print("Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
