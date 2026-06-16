class Person :
    def walk(self):
        print("Person Can Walk")
    def talk(self) :
        print("Person Can Talk")
        
class Teacher(Person):
    def teach(self):
        print("Teacher Can Teach students")
        
class Student(Person):
    def study(self):
        print("Student Can Study")
    
## Create Object of Teacher class
t1 = Teacher()
t1.walk() #call walk method
t1.teach() #call teach method
t1.talk() #call talk method

print("---------------------------")

## Create Object of Student class
s1 = Student()
s1.walk() #call walk method
s1.study() #call study method
s1.talk() #call talk method