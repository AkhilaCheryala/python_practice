marks =[]
n = int(input(f'enter no of students: '))
for i in range (n):
    mark = int(input(f"enter mark {i+1}: "))
    marks.append(mark)
marks.sort()
print(marks[-1])
