marks =[]
n = int(input('no of students: '))
for i in range(n):
    mark =int(input(f"enter mark {i+1}: "))
    marks.append(mark)
    
search = int(input("enter a mark to search: "))

count =0
for m in marks:
   if m ==search:
       count +=1
       #decision should be outside the loop
if count>0:
    print('marks appears',count,'times')
else:
       print("not found")