students = {"Arav", "Arav", "Abhay", "Yug", "Vansh", "Rahul"}
print(students)

students.add("Raghav")
students.add("Neah")
print(students)


Marks = {
    "Arav" : {
        "marks" : 55
    },
    "Abhay" : {
        "marks" : 60
    },
    "Vansh" : {
        "marks" : 78
    },
    "Yug" : {
        "marks" : 89
    }
    
}

for s in Marks:
    print(s)
    if s["marks"] >= 75 :
        print(s," : Distinction")
    elif s["marks"] >= 60:
        print(s, " : Pass")
    else:
        print(s, " : Fail")