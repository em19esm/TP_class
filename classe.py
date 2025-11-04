from student import Student
class Class:
    def __init__(self,classname:str):
        self.classname=classname
        self.students= {}
    
    
    def add_student(self, student: Student):
        key=f"{student.first_name} {student.last_name}"
        self.students[key]=student
        

    def __len__(self):
        return len(self.students)

    def __repr__(self):
        count=len(self.students)
        return f"Class{self.classname}-{count} student(s)"
    
    def get_student(self,first_name,last_name):
        return None
    
    def load_students_from_file(self,filename):
        with open(filename,'r',encoding='utf-8') as file:
            for line in file:
                first_name,last_name=line.strip().split(',')
                student=Student(first_name,last_name)
                self.add_student(student)


classe = Class("P20")
student = Student("Matthieu", "Mazière")
classe.add_student(student)
if len(classe) != 1:
    raise Exception('OOPS - There is an issue in your __len__ method.')
if repr(classe) != "Class P20 - 1 student(s)":
    raise Exception('OOPS - There is an issue in your __repr__ method.')
  


