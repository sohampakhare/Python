import numpy as np
import matplotlib.pyplot as plt

students = np.array([
    "Prithvi", "Vaibhav", "Atharv",
    "Shruti", "Abhilasha"
])

marks = np.array([
    [15,43,44,75,72],
    [45,35,86,98,12],
    [56,89,57,63,72],
    [78,85,96,88,82],
    [78,52,96,33,82]
])

sub = ["Python", "DSA", "ADBMS", "NT", "Subject 5"]

print(marks)
print(sub)

# Subject-wise average
sub_avg = marks.mean(axis=0)

# Student-wise average
std_avg = marks.mean(axis=1)

print("Subject average:", sub_avg)
print("Student average:", std_avg)

# Line graph - Subject-wise average

# plt.plot(
#     sub,
#     sub_avg,
#     color="blue",
#     marker="*",
#     linestyle="-",
#     linewidth=2,
#     markersize=8
# )

# plt.title("Subject Wise Average")
# plt.xlabel("Subjects")
# plt.ylabel("Average Marks")
# plt.ylim(0, 100)
# plt.grid(True)
# plt.show()


#barchart 

# plt.bar(
#     students,
#     std_avg,
#     color=["blue","green","orange","purple"]
# )
# plt.title("student wise avg")
# plt.xlabel("students")
# plt.ylabel("avrage")
# plt.ylim(0,100)
# plt.grid(axis='y')
# plt.show()


#multipal line plot

plt.plot(sub,marks[0],marker="o",label="pri")
plt.plot(sub,marks[1],marker="s",label="vai")
plt.plot(sub,marks[2],marker="^",label="ath")
plt.plot(sub,marks[3],marker="d",label="shi")
plt.plot(sub,marks[4],marker="*",label="abilasha")

plt.title("subject wise student performance")
plt.xlabel("students")
plt.ylabel("marks")

plt.ylim(0,100)
plt.legend()
plt.grid(True)
plt.show()

