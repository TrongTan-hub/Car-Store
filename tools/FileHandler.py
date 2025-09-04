from typing import TypeVar,Generic
from abc import ABC,abstractmethod
from data import Brand
E= TypeVar('E')
class File_handler(Generic[E],ABC):
    def __init__(self,file_name: str):
        self.file_name = file_name
    def read_file(self,file_name:str) ->E:
        brands=[]
        try:
            with open(file_name) as f:
                for line in f:
                    line=line.strip()
                    if line:
                        brand= self.handler_file(line)
                        brands.append(brand)
            return brands
        except FileNotFoundError:
            print(f'File {file_name} not found')
            return []
        except Exception as e:
            print(f"Error reading file {file_name}: {e}")
            return []
    def saving_data(self,data:E) -> None:
        with open(self.file_name,'a') as f:
            f.write(data + '\n')
    @abstractmethod
    def handler_file(self, line: str) -> Brand:
        pass