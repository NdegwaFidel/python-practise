class Student:
    def __init__(self,name,admission,marks):
        self.name=name
        self._admission=admission
        self.__marks=marks
    @property
    def admission(self):
        return self._admission
    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self,new_marks):
        if  0 <= new_marks <=100:
            self.__marks=new_marks
        else:
            print('Invalid salary')
    def display_details(self):
        print(self.admission)
        print(self.name)
        print(self.marks)
        if 70 <= self.marks <=100:
            print('A')
        elif 60 <=self.marks <=69:
            print('B')
        elif 50 <=self.marks <= 59:
            print('C')
        elif 40 <= self.marks <= 49:
            print('D')
        else:
            print('F')
student1=Student('James','SCT001',75)
student1.display_details()

student1.marks=90
student1.display_details()
        
student1.display_details()
student1.marks=120

