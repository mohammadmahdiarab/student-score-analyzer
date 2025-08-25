students = []

i = int(input("How many students are in the class: "))
n= 1
while i > 0:
    name = input(f"Enter student name {n}: ")
    course = input(f"Enter course name {n}: ")
    score = float(input(f"Enter final score {n}: "))
    
    students.append({
                    "name": name,
                     "course": course,
                     "score": score
                     })
    n+=1
    i -= 1  

total_score = 0
for student in students:
    total_score += student["score"]
average_score = total_score / len(students)

max_score_student = students[0]
min_score_student = students[0]

for student in students:
    if student["score"] > max_score_student["score"]:
        max_score_student = student
    if student["score"] < min_score_student["score"]:
        min_score_student = student

print(f"Class average score: {average_score}")
print(f"Biggest score by: {max_score_student['name']} - {max_score_student['score']}")
print(f"Smallest score by: {min_score_student['name']} - {min_score_student['score']}")
