import  numpy as np

marks=np.array([
    [15,20,45,32],
    [73,65,98,78],
    [13,24,48,62],
    [85,53,25,63],
])

# print(marks)
# print(marks.ndim)
# print(marks.shape)
# print(marks.size)
# print(marks.dtype)

#indexing an dslicing

print(marks[0])#marksof first student
print(marks[:,1]) #marks of second  subject
print(marks[1,2])#marks of second student third subject
print(marks[0:2,:])#marks of 


#matematical operation

print(marks+5)
print(marks *2 )
print(marks-10)
print(marks/2)


#aggregation funtions

# print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

#axis oprations


print(marks.mean(axis=0)) #subject wise average
print(marks.mean(axis=1))#subject wise average