#method overriding using hierarchial inheritance
class Animal:
    def sound(self):
        print("Each animal will make different sound")
class Dog(Animal):
    def sound(self):
        print("Dog will bark")
class Cat(Animal):
    def sound(self):
        print("Cat Meows")
ob1=Dog()
print(ob1.sound())
ob2=Cat()
print(ob2.sound())
