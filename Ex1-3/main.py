from elevator import Elevator
from building import Building
def main():
    elevator = Elevator(1, 100, False)

    elevator.goto_floor(50)
    elevator.goto_floor(1)

    print("Building")

    building = Building(1, 100, 10)

    building.run_elevator(5, 50)

    building.fire_alarm() #! lol



main()