from data.Car import  Car
from data.BrandList import BrandList
from tools import Menu,Inputter,File_handler
from typing import List
class ParseFile(File_handler):
     def __init__(self, file_name: str):
         super().__init__(file_name)

     def handler_file(self, line:str) -> Car:
        parts = line.split(',')
        cID = parts[0].strip()
        bID = parts[1].strip()
        cColor = parts[2].strip()
        fID = parts[3].strip()
        eID = parts[4].strip()
        car = Car(cID, bID, cColor, fID, eID)
        return car

class CarList(List[Car]):
    def __init__(self):
        super().__init__()
       #format <ID, brand ID, color, frame ID, engine ID>
       
        self.file_handler = ParseFile("Car.txt")
        self.inputter = Inputter()
        self.menu = Menu("Menu các xe: ", [])  
        self.brand_list = BrandList()
  
    def read_from_file(self,file_name:str)->bool:
        try:
            Cars= self.file_handler.read_file(file_name)
            self.clear()
            self.extend(Cars)
            return True
        except Exception as e:
            print(f"Lỗi khi đọc file: {e}")
            return False
  
    def save_to_file(self, file_name: str) -> bool:
        try:
            self.file_handler.saving_file(file_name, self)
            return True
        except Exception as e:
            print(f"Lỗi khi ghi file: {e}")
            return False
  
    def set_brand_list(self,brand_list:BrandList):
       self.brand_list=brand_list

    def search_cID(self, cID: str) -> Car:
        for car in self:
            if car.get_cID() == cID:
                return car
        return None
    
    def search_fID(self,fID:str)->Car:
        for car in self:
            if car.get_fID() == fID:
                return car
        return None
    #search eID
    def search_eID(self,eID:str)->Car:
        for car in self:
            if car.get_eID() == eID:
                return car
        return None
    #add car
    def isDup(self, cID:str)->bool:
        return any(car.get_cID() == cID for car in self)

    def add_car(self):
        print(f'Nhập thông tin xe mới: ')
        while True:
            cID=self.inputter.get_string('Nhập mã hiệu xe: ', 'Mã không được bỏ trống',)
            if not self.isDup(cID):
                break
            print(f'Mã hiệu xe {cID} đã tồn tại. Vui lòng nhập mã khác.')
        brand=self.brand_list.get_UserChoice()
        while True:
            fID=self.inputter.get_string_regex('Nhập mã hiệu xuất xứ: ', 'Mã không hợp lệ',r'^F/\d{4}$')
            if not any(car.get_fID() == fID for car in self):
                break
            print(f'Mã hiệu xuất xứ {fID} đã tồn tại. Vui lòng nhập mã khác.')
        while True:
            eID=self.inputter.get_string_regex('Nhập mã hiệu động cơ: ', 'Mã không hợp lệ',r'^E/\d{4}$'  )
            if not any(car.get_eID() == eID for car in self):
                break
            print(f'Mã hiệu động cơ {eID} đã tồn tại. Vui lòng nhập mã khác.')
        cColor=self.inputter.get_string('Nhập màu xe: ', 'Màu không được bỏ trống',)
        car=Car(cID, brand, cColor, fID, eID)
        self.append(car)
        print(f'Đã thêm xe với mã hiệu: {cID}')
        return car

    def remove_car(self) -> bool:
        cID = self.inputter.get_string('Nhập mã hiệu xe cần xóa: ', 'Mã không được bỏ trống')
        car = self.search_cID(cID)
        print(f'Thông tin xe hiện tại: {car}')
        if car:
            self.remove(car)
            print(f'Đã xóa xe với mã hiệu: {cID}')
            return True
        print(f'Không tìm thấy xe với mã hiệu: {cID}')
        return False
    def print_base_brand(self):
        part_of_brand = self.inputter.get_string('Nhập tên thương hiệu xe: ', 'Tên không được bỏ trống')    
        is_found = False
        for car in self:
            if part_of_brand in car.get_bID():
                print(car)
                is_found = True
        if not is_found:
            print(f'Không tìm thấy xe với thương hiệu: {part_of_brand}')
    def update_car(self):
        cID = self.inputter.get_string('Nhập mã hiệu xe cần cập nhật: ', 'Mã không được bỏ trống')
        car = self.search_cID(cID)
        print(f'Thông tin xe hiện tại: {car}')
        if car:
            # Cập nhật thông tin xe
            new_bID = self.brand_list.get_UserChoice()
            new_cColor = self.inputter.get_string('Nhập màu xe mới: ', 'Màu không được bỏ trống')
            new_fID = self.inputter.get_string_regex('Nhập mã hiệu xuất xứ mới: ', 'Mã không hợp lệ', r'^F/\d{4}$')
            new_eID = self.inputter.get_string_regex('Nhập mã hiệu động cơ mới: ', 'Mã không hợp lệ', r'^E/\d{4}$')
            car.set_bID(new_bID)
            car.set_cColor(new_cColor)
            car.set_fID(new_fID)
            car.set_eID(new_eID)
            print(f'Đã cập nhật xe với mã hiệu: {cID}')
            return True
        print(f'Không tìm thấy xe với mã hiệu: {cID}')
        return False
    def list_car(self):
        if not self:
            print('Danh sách xe rỗng.')
            return
        for car in self:
            print(car)
