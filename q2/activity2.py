
# a.) What is duck typing, as explained in the video?
# Duck typing lets different types of objects work the same way as long as they have the required methods and attributes. 

# b.) What did the Car class need to have so it could work inside the same loop as Dog and Cat, even if it does not inherit from the Animal class
# Although though Car isn't part of the Animal class and doesn't inherit from it, it can still work alongside Dog and Cat simply by having its own move() method.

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

c.) How does the code in 2.2 demonstrate polymorphism?
The start_trip() function can handle all three objects w/o needing separate functions for each one. This is possible because they all have a move() method, even though each one behaves differently.
