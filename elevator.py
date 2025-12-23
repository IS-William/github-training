class Elevator:
    def __init__(self,current_floor: int):
        self.current_floor = current_floor
    def display_floor(self):
        print(self.current_floor)
    def move(self,current:int,floor:int):
        self.current_floor = floor
        self.display_floor()
elevator1 = Elevator(1)
elevator2 = Elevator(1)
while True:
    print("Elevator1 current floor",elevator1.current_floor)
    print("Elevator2 current floor",elevator2.current_floor)
    user_current = int(input("Enter your current floor (1-10):"))
    desired_floor = int(input("Enter your desired floor (1-10):"))
    distance1 = abs(elevator1.current_floor - user_current)
    distance2 = abs(elevator2.current_floor - user_current)
    if distance1 <= distance2:
        if elevator1.current_floor != user_current:
            elevator1.move(elevator1.current_floor,user_current)
        elevator1.move(elevator1.current_floor,desired_floor)
    else:
        if elevator2.current_floor != user_current:
            elevator2.move(elevator2.current_floor,user_current)
        elevator2.move(elevator2.current_floor,desired_floor)
