from car import Car
import random


class Race:
    name: str
    distance_km: int
    cars: list[Car]

    def __init__(self, name: str, distance: int, cars: list[Car]) -> None:
        self.name = name
        self.distance_km = distance
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            car.accelerate(random.randint(-10, 15))
            # * drive now defaults to 1hr
            car.drive()
        pass

    def race_finished(self) -> bool:
        return any([car.traveled_dist > self.distance_km for car in self.cars])

    def print_status(self):
        [print(car) for car in self.cars]
