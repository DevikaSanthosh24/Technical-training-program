from abc import ABC, abstractmethod

# Abstraction
class Employee(ABC):

    @abstractmethod
    def work(self):
        pass


# Encapsulation
class Manager(Employee):

    def __init__(self):
        self.__salary = 50000

    def getsalary(self):
        return self.__salary

    def work(self):
        print("Manager manages the team")


class Programmer:

    def coding(self):
        print("Programmer writes code")


# Hybrid Inheritance
class TeamLead(Manager, Programmer):

    def display(self):
        print("Salary:", self.getsalary())
        self.work()
        self.coding()


ob = TeamLead()
ob.display()