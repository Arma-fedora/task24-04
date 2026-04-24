class Student():

    def __init__(self, name, group):

        self.name = name
        self.group = group
        self.grade = []

    def add_grade(self, grade):

        if 1<grade<6:

            self.grade.append(grade)
        
    def average_grade(self):

        if self.grade:

            s = 0
            for i in self.grade:
                s+=i
            return s/len(self.grade)
        else:
            return 0.0
    

    def info(self):

        return f'{self.name}, group number {self.group}, middle mark: {self.average_grade()}'



s = Student("Анна", "ФИПМ_21")
s.add_grade(5)
s.add_grade(4)
s.add_grade(3)
print(s.average_grade())   # 4.0
print(s.info())            # "Анна, группа ФИПМ_21, средний балл: 4.0"
