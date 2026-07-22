class Vehicle():
    def drive(self):
        print("Driving Vehicle")
        
class Car(Vehicle):
    def drive(self):
        print('Car')

class EV(Car):
    def drive(self):
        print('Driving EV')

class ICE(Car):
    def drive(self):
        print('Driving ICE')

c1=EV()
c1.drive()

c2=ICE()
c2.drive()