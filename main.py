class Device:
    def __init__(self, name, power):
        self.name = name
        self._power = power


class Laptop(Device):
    def __init__(self, name, power, battery):
        super().__init__(name, power)
        self._battery = battery

    def use(self, x):
        self._battery -= x
        print(f"Battery:{self._battery}")

    def charge(self, x):
        self._battery += x
        print(f"Battery:{self._battery}")


l1 = Laptop("HP", 65, 100)

l1.use(20)
l1.charge(10)
