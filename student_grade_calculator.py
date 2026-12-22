student_name=(input("enter the student's name:"))
subjects=["English","Telugu","Maths","Social","Science"]
marks={}
for subject in subjects:
    marks[subject]=int(input("enter the marks for "+subject+":"))
total_marks=sum(marks.values())
maximummarks=len(subjects)*100
percentage=total_marks/maximummarks*100
Grade=" "
if(percentage>=90):
    Grade="O"
elif(percentage>=80):
    Grade="A"
elif(percentage>=70):
    Grade="B"
elif(percentage>=60):
    Grade="C"
else:
    Grade="F"
student_details={"name":student_name,
                 "subjects": marks,
                 "total":total_marks,
                 "percentage":percentage,
                 "Grade":Grade
}
print(student_details)