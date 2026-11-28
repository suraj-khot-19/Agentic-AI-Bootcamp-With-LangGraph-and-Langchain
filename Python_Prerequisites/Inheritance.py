class Car:
    def __init__(self, enginetype, brand):
        self.enginetype = enginetype
        self.brand = brand
    
    def drive(self, speed):
        print(f"You are driving {self.brand} brand car of type {self.enginetype} at speed of {speed}")
    
obj = Car("Petrol", "Tata")
obj.drive("250KM/hr")

class Tesla(Car):   #way to inherit the class
    def __init__(self, enginetype, brand, speed):
        super().__init__(enginetype,brand) #way to call super class constructor or function
        self.speed=speed
        super().drive(speed)

obj2= Tesla("Electric", "Tesla", "300KM/hr")
obj2.drive("300km/hr")
