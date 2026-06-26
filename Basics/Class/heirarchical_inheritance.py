class Shape():
    def show_shape(self):
        print('Shape')

class Circle(Shape):
    def show_shape(self):
        print('Circle')
        
class Rectangle(Shape):
    def show_shape(self):
        super().show_shape()
        print('Rectangle')
        
c=Circle()
r=Rectangle()
c.show_shape()
r.show_shape()