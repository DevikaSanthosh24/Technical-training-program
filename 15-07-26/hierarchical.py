class Central_gov:
    def scheme(self):
        print("Central government provide national schemes")
class Kerala_gov(Central_gov):
    def state_scheme(self):
        print("Kerala Govt. provide state schemes for their state")
class TamilNadu_gov(Central_gov):
    def state_scheme(self):
        print("TamilNadu Govt. provide state schemes for their state")
ob1=Kerala_gov()
print(ob1.scheme())
print(ob1.state_scheme())
ob2=TamilNadu_gov()
print(ob1.scheme())
print(ob2.state_scheme())