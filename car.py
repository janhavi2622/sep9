#Create one class of your choice with minimum 3 attributes. 2 are instance and 1 is class variable. create instance methods , class method and static method in it of your choice. 
			
class Car:
    wheels = 4

    def __init__(self, brand, model):
        self.brand = brand      
        self.model = model    


    def car_info(self):
        return f"{self.brand} {self.model} has {Car.wheels} wheels."

    @classmethod
    def change_wheels(cls, new_wheel_count):
        cls.wheels = new_wheel_count
        return f"Number of wheels changed to {cls.wheels}."

    @staticmethod
    def is_motor_vehicle():
        return "Yes, a car is a motor vehicle."

c1 = Car("Toyota", "Innova")
c2 = Car("Tesla", "Model S")

print(c1.car_info())   
print(c2.car_info())   

print(Car.change_wheels(6))   
print(c1.car_info())   
print(Car.is_motor_vehicle()) 