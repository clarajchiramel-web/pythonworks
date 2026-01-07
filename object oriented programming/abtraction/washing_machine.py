from abc import ABC
from abc import abstractmethod

class WashingMachine(ABC):
    @abstractmethod
    def switch_on(self):
        pass
    @abstractmethod
    def cleaing(self):
        pass
    @abstractmethod
    def drier(self):
        pass
    @abstractmethod
    def switch_off(self):
        pass

class WhirlPool(WashingMachine):
    def switch_on(self):
        print("washingmachine switch on")

    def cleaing(self):
        print("washingmachine is cleaing ")

    def drier(self):
        print("washingmachine is drying")

    def switch_off(self):
        print("washingmachine switch off")

wm_instance=WhirlPool()
wm_instance.switch_on()
wm_instance.switch_off()   
wm_instance.cleaing()
wm_instance.drier()                 
