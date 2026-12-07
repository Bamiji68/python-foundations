scores = [90, 65, 44, 68, 52, 76, 80, 30]
total = 0
for score in scores:
    total += score
average = total / len(scores)
if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 45:
    grade = "D"
else:
    grade = "F"

print("Total Score:", total)
print("Average Score:", average)
print("Final Grade:", grade)