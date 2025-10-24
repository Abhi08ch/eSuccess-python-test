#Q2: File Handling

def read_file(file_path):
    students =[]
    with open(file_path, 'r') as file:
        for line in file:
            name, marks = line.strip().split(',')
            students.append((name.strip(), int(marks.strip())))
    return students
        
def top_3_students(students):
    top_students = sorted(students, key=lambda x: x[1], reverse=True)[:3]
    return top_students

def avg_marks(students):
    total = sum(marks for _, marks in students)
    return total/len(students)

file_path = 'students.txt'
students = read_file(file_path)
print("Top 3 students: ", top_3_students(students))
print("Average marks of class: ", avg_marks(students))