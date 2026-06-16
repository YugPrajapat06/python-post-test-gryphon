import os

f = open("employee.txt","w")
for i in range(5):
    name = input("Name of Employee : ")
    salary = int(input("Salary is : "))
    f.write(f"{name} / Salary : {salary}\n")
f.close()

f = open("employee.txt", "r")
data = f.read()
print(data)
f.close()

f = open("employee.txt","a")
f.write(f"Sarthak Sharma / Salary : 200000")
f.write(f"Sohil Shukla / Salary : 500000")
f.close()

f = open("employee", 'r')
updated_data = f.read()
print("Updated data : \n",updated_data)
f.close()


os.remove("employee.txt")