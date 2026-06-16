def InvalidAgeError(self):
    print("Invalid Age")
    
def InvalidMarksError(self):
    print("Invalid Marks")
    
def student(age,marks):
    
    if age < 15 or age > 30:
        InvalidAgeError()
    else:
        print("Valid Age")
    if marks < 0 or marks > 100:
        InvalidMarksError() 
    else:
        print("Valid Marks")  
    
try:
    age = int(input("Enter Your Age : "))
    marks = int(input("Enter Your Marks : "))
    student(age, marks)
except: 
    print("Invalid Input")
finally:
    print("Wish You a good day, Thank You!")