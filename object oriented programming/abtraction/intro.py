"""
abstraction:
===========
hiding implimentation details
ABC (abstract base class)

"""

from abc import ABC
from abc import abstractmethod
class Car(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def accelarate(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class Swift(Car):
    def start(self):
        print("swift is starting")

    def accelarate(self):
        print("swift is accelarating ")

    def stop(self):
        print("swift is stoping")

swift_instance=Swift()
swift_instance.start()
swift_instance.accelarate()
swift_instance.stop ()                   


