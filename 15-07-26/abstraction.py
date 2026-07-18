from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass
class SBIATM(ATM):
    def withdraw(self):
        print("Money withdrawn from SBI atm successfully!")
class IndianATM(ATM):
    def withdraw(self):
        print("Money withdrwan from Indian Bank ATM")

ob=SBIATM()
print(ob.withdraw())
ob2=IndianATM()
print(ob2.withdraw())