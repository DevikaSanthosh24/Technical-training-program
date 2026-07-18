class Punjab:
    def Pcapital(self):
        print("Chandigarh is Punjab's capital")
class Haryana:
    def Hcapital(self):
        print("Chandigarh is Haryana's capital")
class Chandigarh(Punjab,Haryana):
    def capital(self):
        print("Chandigarh is a union territory.Capital for both Punjab and Haryana")
ob1=Punjab()
print(ob1.Pcapital())
ob2=Haryana()
print(ob2.Hcapital())
ob3=Chandigarh()
print(ob3.Pcapital())
print(ob3.Hcapital())
print(ob3.capital())






