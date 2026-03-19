class Car:
    reg_num: str
    max_spd: int
    cur_spd: int
    traveled_dist: int

    def __init__(self, reg_num: str, max_spd: int):
        self.reg_num = reg_num
        self.max_spd = max_spd
        self.cur_spd = self.traveled_dist = 0

    def __str__(self):  # *slight smurfing here
        return f"Registration number: {self.reg_num} | Max speed: {self.max_spd} | Current speed: {self.cur_spd} | Traveled distance: {self.traveled_dist}"

    def accelerate(self, delta_v: int):
        new_spd = self.cur_spd + delta_v

        if new_spd > self.max_spd:
            new_spd = self.max_spd
        elif new_spd < 0:
            new_spd = 0

        self.cur_spd = new_spd

    def drive(self, time_hrs: int = 1):
        self.traveled_dist = self.traveled_dist + self.cur_spd * time_hrs