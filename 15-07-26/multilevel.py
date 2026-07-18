class CSE:
    def computer(self):
        print("Here you can learn hardware and software")
class IT(CSE):
    def software(self):
        print("Here you can bulid software tools and application") 
class AI(IT):
    def machinelearning(self):
        print("Here you can develop ML Algorithms")
ob1=AI()
print(ob1.computer())
print(ob1.software()) 
print(ob1.machinelearning())    