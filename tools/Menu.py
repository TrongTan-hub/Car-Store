from typing import TypeVar, Generic 
from tools import Inputter
E = TypeVar('E')
class Menu(Generic[E]):
    def __init__(self, title: str, options: list[E]):
        self.title = title
        self.options = options
    def add_new_option(self, newOpt: str):
        self.options.append(newOpt)
    def displayMenu(self):
        for i, opt in enumerate(self.options):
            print(f"{i + 1}. {opt}")
    def getChoice(self):
        return Inputter.getAnInteger(f'Nhập lựa chọn của bạn: ', 1, len(self.options))
    def ref_getChoice(self)->E:
        self.displayMenu()
        choice = self.getChoice()
        return self.options[choice - 1]
