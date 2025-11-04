from collections import defaultdict

class Student:
    def __init__(self, first_name: str, last_name: str):
        self.first_name=first_name
        self.last_name=last_name
        self.Note={}

    def __repr__(self):
        return f"{self.first_name} {self.last_name}"

    
    def add_grade(self,topic: str, grade: float):
        self.topic=topic
        self.grade=grade
        if self.topic in self.Note:
            self.Note[topic].append(self.grade)
        else:
            self.Note[topic]=[self.grade]
        return self.Note
    
    def followed_topics(self):
        print (self.Note.keys())
        return self.Note.keys()
    
    def compute_average(self,topic: str):
        if topic not in self.Note.keys():
            return -1
        else:
            s=0
            for e in self.Note[topic]:
                s+=e
            return s/len(self.Note[topic])
    
    def report(self):
        """ génère un rapport formaté des moyennes par matière """
        report_lines = []
        header = f"Report for student {self.first_name} {self.last_name}"
        report_lines.append(header)
        report_lines.append("+===============+===============+")
        report_lines.append("|     Topic     |    Average    |")
        report_lines.append("+===============+===============+")
        
        for topic in self.followed_topics():
            average = self.compute_average(topic)
            report_lines.append(f"|  {topic:<13}|    {average:>6.2f}     |") # Format topic left-aligned in 13 spaces, average right-aligned in 6 spaces with 2 decimals
            report_lines.append("+---------------+---------------+")
        
        return "\n".join(report_lines)
    
try:
    reference_lines = ['Report for student Albert Einstein',
                       '+===============+===============+',
                       '|     Topic     |    Average    |',
                       '+===============+===============+',
                       '|  Mathematics  |     12.80     |',
                       '+---------------+---------------+',
                       '|  Scubadiving  |     12.50     |',
                       '+---------------+---------------+']

    student = Student("Albert", "Einstein")
    student.add_grade("Mathematics", 12.80)
    student.add_grade("Scubadiving", 12.50)
    report = student.report()
    report_lines = report.strip().split('\n')
    for i, (lineref, linestudent) in enumerate(zip(reference_lines, report_lines), start=1):
        assert lineref == linestudent, f"Ligne {i} : attendu = {lineref}// obtenu = {linestudent}"
except AssertionError as e:
    print("Les deux chaines sont différentes")
    print(e)
except Exception as e:
    print("OOPS - Something's wrong")
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works !')
        



try:
    student = Student("Achille", "Talon")
    if repr(student) != "Achille Talon":
        raise Exception("There is an issue in your __repr__ method.")
except Exception as e:
    print('OOPS - There is an issue in your code.')
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works !')

try:
    student = Student("Achille", "Talon")
    student.add_grade("History", 10.)
    student.add_grade("History", 12.)
except Exception as e:
    print('OOPS - There is an issue in your add_grade method.')
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works !')

try:
    student = Student("Achille", "Talon")
    student.add_grade("History", 10.)
    topics = student.followed_topics()
    if len(topics) != 1 or "History" not in topics:
        raise Exception(f"Expecting ['History'] got {topics}")
except Exception as e:
    print('OOPS - There is an issue in your followed_topics method')
    print(f"Error message : {e}")
else:
    print('Congrats ! Your implementation works !')

