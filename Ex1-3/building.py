from elevator import Elevator


class Building:

    elevators: list[Elevator] = []

    def __init__(self, bottom_floor: int, top_floor: int, num_elevators: int) -> None:
        self.elevators = [
            Elevator(bottom_floor, top_floor) for _ in range(num_elevators)
        ]

    def run_elevator(self, elevator_idx: int, dest_floor: int):
        constrained_idx = 0
        if elevator_idx < 0:
            pass
        elif elevator_idx > len(self.elevators) - 1:
            constrained_idx = len(self.elevators) - 1

        self.elevators[elevator_idx].goto_floor(dest_floor)

    def fire_alarm(self):
        for elevator in self.elevators:
            elevator.goto_floor(-1)
