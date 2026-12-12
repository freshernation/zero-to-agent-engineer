# Day 3, exercise 1
# Ask:   Score:
# Print: Grade: A     (A >=90, B >=80, C >=70, D >=60, else F)


score = int(input("Score :  "))

if score >= 90 :
  grade = "A"
elif score >= 80 :
  grade = "B"
elif score >= 70 :
  grade = "C"
elif score >= 60 :
  grade = "D"
else :
  grade = "F" 
print("Grade:", grade)
