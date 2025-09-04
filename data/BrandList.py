from tools import File_handler,Inputter,Menu
from data.Brand import Brand
from typing import List
class Parse_file(File_handler):
            def handler_file(self, line:str) -> Brand:
                #B7-2018, BMW 730Li (2018), Harman Kardon: 3.749
                parts = line.split(',')
                bID= parts[0].strip()
                bName = parts[1].strip()
                sub=parts[2].strip()
                sub_parts = sub.split(':')
                bSound = sub_parts[0].strip()
                price=float(sub_parts[1].strip())
                return Brand(bID, bName, bSound, price)

class BrandList(List[Brand]):
    def __init__(self):
        super().__init__()
        self.file_handler = Parse_file("Brand.txt")
        self.inputter = Inputter()
        self.menu = Menu("Menu các thương hiệu xe: ", [])
  

    def read_from_file(self, file_name: str) -> bool:
        try:
            brands = self.file_handler.read_file(file_name)
            self.clear()
            self.extend(brands)
            return True 
        except Exception as e:
            print(f"Lỗi khi đọc file: {e}")
            return False

    def save_to_file(self, file_name: str) -> bool:
        try:
            self.file_handler.write_file(file_name, self)
            return True
        except Exception as e:
            print(f"Lỗi khi ghi file: {e}")
            return False

    def search_bID(self,bID:str)->Brand:
        for brand in self:
            if brand.bID == bID:
                return brand
        return None

    def isDup(self, bID:str)->bool:
        return any(brand.bID == bID for brand in self)

    def add_brand(self) ->Brand:
        print(f'Nhập thông tin xe mới: ')
        while True:
            bID = self.inputter.get_string('Nhập mã hiệu xe: ', 'Mã không được bỏ trống',)
            if not self.isDup(bID):
                break
            print(f'Mã hiệu xe {bID} đã tồn tại. Vui lòng nhập mã khác.')
        bName = self.inputter.get_string('Nhập tên xe: ', 'Tên không được bỏ trống',)
        bSound = self.inputter.get_string('Nhập hệ thống âm thanh: ', 'Hệ thống âm thanh không được bỏ trống',)
        price = self.inputter.get_float('Nhập giá xe: ', 'Giá không được bỏ trống',)
        brand = Brand(bID, bName, bSound, price)
        self.append(brand)
        print(f'Đã thêm thương hiệu xe với mã hiệu: {bID}')
        return brand

    def remove_brand(self) -> bool:
        bID=self.inputter.get_string('Nhập mã hiệu xe cần xóa: ', 'Mã không được bỏ trống')
        brand = self.search_bID(bID)
        if brand:
            self.remove(brand)
            return True
        return False

    def get_UserChoice(self):
        brand_menu=Menu('Menu các  thương hiệu xe: ')
        return brand_menu.ref_getChoice(self)
 
    def update_brand(self) -> bool:
        bID=self.inputter.get_string('Nhập mã hiệu xe cần cập nhật: ', 'Mã không được bỏ trống')
        brand = self.search_bID(bID)
        if not brand:
            print(f'Không tìm thấy thương hiệu xe với mã {bID}.')
            return False
        print(f'Nhập thông tin cập nhật cho thương hiệu xe {bID}: ')
        bName = self.inputter.get_string('Nhập tên xe mới: ', 'Tên không được bỏ trống')
        bSound = self.inputter.get_string('Nhập hệ thống âm thanh mới: ', 'Hệ thống âm thanh không được bỏ trống')
        price = self.inputter.get_float('Nhập giá xe mới: ', 'Giá không được bỏ trống')
        brand.bName = bName
        brand.bSound = bSound
        brand.price = price
        print(f'Đã cập nhật thông tin cho xe có mã {bID}.')
        return True

    def search_brand_by_id(self, bID):
        brand = self.search_bID(bID)
        if not brand:
            print(f'Không tìm thấy thương hiệu xe với mã {bID}.')
            return None
        print(brand)

    def list_brand(self):
        for brand in self:
            print(str(brand))
        if not self:
            print('Danh sách thương hiệu xe rỗng.')