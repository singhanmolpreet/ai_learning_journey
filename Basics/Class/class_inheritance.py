class Vehicle():
    def drive(self):
        print("Driving Vehicle")
        
class EV(Vehicle):
    def drive(self):
        print('Driving EV')

car=EV()
car.drive()
