from abc import ABC
from abc import abstractmethod

class Editor(ABC):
    @abstractmethod
    def create_module_package(self):
        pass
    @abstractmethod
    def edit(self):
        pass
    @abstractmethod
    def execute(self):
        pass
    @abstractmethod
    def debug(self):
        pass


class VsCode(Editor):
    def create_module_package(self):
        print("vscode create modle package")

    def edit(self):
        print("vscode edit") 

    def execute(self):
        print("vscode execute")

    def debug(self):
        print("vscode debug")


VsCode_instance=VsCode()
VsCode_instance.create_module_package()
VsCode_instance.debug()
VsCode_instance.execute()
VsCode_instance.edit()


