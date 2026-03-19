class Elevator:
    bottom_floor: int
    top_floor: int
    cur_floor: int

    print_dbg: bool

    def __init__(
        self, bottom_floor: int, top_floor: int, print_dbg: bool = True
    ) -> None:
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.cur_floor = bottom_floor
        self.print_dbg = print_dbg

    def floor_down(self):
        self.cur_floor = (
            self.cur_floor - 1
            if self.cur_floor > self.bottom_floor
            else self.bottom_floor
        )
        if self.print_dbg:
            print("Going down")

    def floor_up(self):
        self.cur_floor = (
            self.cur_floor + 1 if self.cur_floor < self.top_floor else self.top_floor
        )
        if self.print_dbg:
            print("Going up")

    def goto_floor(
        self, floor: int
    ):  #! assuming that we clamp the value to not go over the floor limit

        constrained_floor = 0

        if floor > self.top_floor:
            constrained_floor = self.top_floor
        elif floor < self.bottom_floor:
            constrained_floor = self.bottom_floor
        else:
            constrained_floor = floor

        delta_floor = constrained_floor - self.cur_floor

        while delta_floor != 0:
            if self.print_dbg:
                print(f"Elevator at {self.cur_floor}, delt_floor = {delta_floor}")

            if delta_floor > 0:
                self.floor_up()
                delta_floor = delta_floor - 1

            elif delta_floor < 0:
                self.floor_down()
                delta_floor = delta_floor + 1
        if self.print_dbg:
            print(f"Movement done, elevator at: {self.cur_floor}\n")
