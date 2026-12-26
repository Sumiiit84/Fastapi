import random
from datetime import date
#Q1. Create a Patient class with Patient ID, Name and Age. (4)
class Patient:
    def __init__(self, pid , name , age):
        self.pid = pid
        self.name = name
        self.age = age
        self.date = date.today
        
        if age <= 0:
            raise ValueError('Error')
            
        self.__diagnosis = None
        
# Q2. Use a constructor to initialize patient details and display them. (4)
    def display(self):
        print("Patient ID :- ", self.pid)
        print("Patient Name:- ", self.name)
        print("patient age :- ", self.age)
        print("Patient appointment date:- ", self.date())
        
    def get_id(self):
        return self.pid
    
    def get_dia(self):
        return self.__diagnosis
    
    def set_dia(self, dia):
        self.__diagnosis = dia
# Q4. Create a Hospital container class to manage multiple patient records. (4)

class Hospital:
    def __init__(self):
        self.l = []
     
    def add(self, obj):
        self.l.append(obj)
        
    def show(self):
        for i in self.l:
            print(i.display())
    
    def random_pid(self):
        r = random.choice(self.l)
        print(r.get_id())
class IndoorPatient(Patient):
    def __init__(self, pid, name, age, room_no, room_charges):
        super().__init__(pid, name, age)
        self.room_no = room_no
        self.room_charges = room_charges

    def display(self):
        super().display()
        print("Room Number:", self.room_no)
        print("Room Charges:", self.room_charges)


# Child Class 2
class OutdoorPatient(Patient):
    def __init__(self, pid, name, age, consultation_fees):
        super().__init__(pid, name, age)
        self.consultation_fees = consultation_fees

    def display(self):
        super().display()
        print("Consultation Fees:", self.consultation_fees)               
try:
    obj1 = Patient('101', 'Sumit', 11)
    obj1.display()
except ValueError as e:
    print(e)
obj2 = Patient('102', 'Kartik', 22)
obj3 = Patient('103', 'Rohan', 23)
obj4 = Patient('104', 'Mahesh', 21)

'''
h = Hospital()
h.add(obj1)
h.add(obj2)
h.add(obj3)
h.add(obj4)

h.random_pid()
'''