# a.) What is duck typing, as explained in the video?
# Duck typing allows different types of objects work together in similar ways if they include the required methods or attributes.

# b.) What did the Car class need to have so it could work inside the same loop as Dog and Cat, even if it does not inherit from the Animal class
# Even though it is not part of the Animal class and it is not inheriting anything from it, Car still works with Dog and Cat by having its own move() method.

#c.) How does the code in 2.2 demonstrate polymorphism?
#The "start_trip()" can handle all three objects without needing separate functions for each one. This is possible because they all have a move() method, even if they all behave diffferently

class Car:
    def move(self):
        print("The car drives on the road.")

class Boat:
    def move(self):
        print("The boat sails on water.")

class Drone:
    def move(self):
        print("The drone flies in the sky.")

def start_trip(vehicle):
    vehicle.move()

car = Car()
boat = Boat()
drone = Drone()

start_trip(car)
start_trip(boat)
start_trip(drone)
