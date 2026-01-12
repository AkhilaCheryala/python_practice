marks =[]
n = int(input("enter no of students: "))
for i in range(n):
    mark = int(input(f"enter mmark {i+1}: "))
    marks.append(mark)
    
highest = marks[0]
for m in marks:
    if m>highest:
        highest =m
print('highest marks is :', highest)