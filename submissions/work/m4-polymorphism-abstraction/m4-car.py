class Engine:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        return "engine on"

    def stop(self):
        self.running = False


class ElectricMotor:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        return "motor humming"

    def stop(self):
        self.running = False


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    @property
    def running(self):
        return self.engine.running

    def start(self):
        result = self.engine.start()
        return f"{self.brand}: {result}"

    def stop(self):
        self.engine.stop()
        return f"{self.brand}: engine off"


car = Car("Tata", Engine())
print(car.start())
print(car.running)
print(car.stop())

ev = Car("Nexon EV", ElectricMotor())
print(ev.start())