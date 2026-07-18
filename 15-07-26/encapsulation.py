class ATM:
    def __init__(self):
        self.__atmpin=0
    def setpin(self,num):
        self.__atmpin=num
    def getpin(self):
        return self.__atmpin
    
ob=ATM()
ob.setpin(4567)
print(ob.getpin())
ob.setpin(2344)
print(ob.getpin())

        