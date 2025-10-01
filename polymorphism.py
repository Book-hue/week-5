class car:
    def move(self):
        print("Driving 🚗")
class plane:
    def move(self):
        print("Flying ✈️")

v1 = car()
v2 = plane()
v1.move()
v2.move()

class boat:
    def move(self):
        print("Sailing ⛵")

vehicles = [car(), plane(), boat()]
for v in vehicles:
    v.move()