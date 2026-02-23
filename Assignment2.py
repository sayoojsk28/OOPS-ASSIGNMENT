class Student:
    Total=0
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        Student.Total+=1

    def avg(self):
        if len(self.marks)==0:
            return 0
        else:
            return sum(self.marks)/len(self.marks)
    
    def grade(self):
        grad=self.avg()
        if grad >= 90:
            return "A+"
        elif grad >= 80:
            return "A"
        elif grad >= 70:
            return "B"
        elif grad >= 60:
            return "C"
        elif grad >= 50:
            return "D"
        else:
            return "F"
        
    def get_details(self):
        avg = self.avg()
        grad = self.grade()
        return {
            "Name": self.name,
            "Marks": self.marks,
            "Average": avg,
            "Grade": grad
        }
    
student1 = Student("Alice", [85, 92, 78])
student2 = Student("Bob", [65, 70, 60])

print(student1.get_details())
print(student2.get_details())
print("Total students:", Student.Total)