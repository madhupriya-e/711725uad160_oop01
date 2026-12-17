
from enum import Enum

class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        lights = list(Light)
        return lights[(lights.index(self) + 1) % len(lights)]

    @property
    def seconds(self):
        return {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }[self]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()
