#single inheritance
class Animal:
    def sound(self):
        print("Each animal will make sound")
#child class
class Dog(Animal):
    def bark(self):
        print("Dog will bark")
ob1=Animal()
print(ob1.sound())
ob2=Dog()
print(ob2.sound())
print(ob2.bark())