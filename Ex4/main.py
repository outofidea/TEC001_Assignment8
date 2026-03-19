from race import Race
from car import Car
from random import randint


def main():
    race_cars = [Car(f"ABC-{i+1}", randint(150, 200)) for i in range(10)]

    race = Race("Grand Demolition Derby", 8000, race_cars)

    hr_ctr = 0

    while not race.race_finished():
        race.hour_passes()
        hr_ctr = hr_ctr + 1
        if hr_ctr % 10 == 0:
            print(f"Hour: {hr_ctr}")
            race.print_status()
            print("\n"*2)

    print("RACE DONE!")
    race.print_status()


main()
