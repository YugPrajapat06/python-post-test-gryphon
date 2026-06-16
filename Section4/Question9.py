import json
students = ["Arav", "Abhay", "Vansh", "Rahul"]


data = []

for i in students :
    name = i
    age = int(input("Enter Your age: "))
    city = input("Enter your City : ")
    course = input("Enter  your Course : ")
    marks = int(input("Enter Your Marks : "))
    
    data.append({
        "name" : name,
        "age" : age,
        "city" : city,
        "course" : course,
        "marks" : marks
    })
    
with open("students.json", "w") as f:
    json.dump(data, f, indent=4)
    
print("Data save to student.json successfully")