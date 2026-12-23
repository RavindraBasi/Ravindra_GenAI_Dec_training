marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)

print("Marks List:", marks_list)
print("List Data Type:", type(marks_list))

print("Marks Tuple:", marks_tuple)
print("Tuple Data Type:", type(marks_tuple))

print("Highest Marks:", max(marks_list))
print("Lowest Marks:", min(marks_list))

passed_students = (
    (marks_list[0] >= 40) +
    (marks_list[1] >= 40) +
    (marks_list[2] >= 40) +
    (marks_list[3] >= 40) +
    (marks_list[4] >= 40)
)

print("Number of Passed Students:", passed_students)

valid_marks = (
    min(marks_list) >= 0 and max(marks_list) <= 100
)

print("All Marks are Valid:", valid_marks)

marks_list[0] = 85
print("Modified List:", marks_list)

print("Original Tuple:", marks_tuple)