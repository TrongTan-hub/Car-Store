import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from data.BrandList import BrandList
from data.CarList import CarList
from tools import Menu,Inputter
class Program:
    def __init__(self):
        self.brand_list = BrandList()
        self.car_list = CarList()
        self.menu = Menu("Cửa hàng xe hơi", [])
        self.inputter = Inputter()
    # tạo menu
    def main(self):
        options = [
            "List all brands",
            "Add a new brand",
            "Search a brand based on its ID",
            "Update a brand",
            "Save brands to the file, named brands.txt",
            "List all cars in ascending order of brand names",
            "List cars based on a part of an input brand name",
            "Add a car",
            "Remove a car based on its ID",
            "Update a car based on its ID",
            "Save cars to file, named cars.txt",
            "Exit"
        ]
        main_menu = Menu("Cửa hàng xe hơi", [])
        for option in options:
            main_menu.add_new_option(option)
        self.menu = main_menu
        self.brand_list.read_from_file("Brand.txt")
        self.car_list.read_from_file("Car.txt") 
        while True:
            self.menu.displayMenu()
            try:
                choice= self.inputter.get_an_integer(f'Nhập lựa chọn của bạn (1-{len(options)}): ',"Nhập lại ", 1, len(options))
                if choice == 1:
                    self.brand_list.list_brand()

                elif choice == 2:
                    self.brand_list.add_brand()

                elif choice == 3:
                    bID = self.inputter.get_string('Nhập mã hiệu xe cần tìm: ', 'Mã không được bỏ trống')
                    brand = self.brand_list.search_brand_by_id(bID)
                    
                elif choice == 4:
                    self.brand_list.update_brand()

                elif choice == 5:
                    self.brand_list.save_to_file("Brand.txt")

                elif choice == 6:
                    self.car_list.list_car()

                elif choice == 7:
                    self.car_list.print_base_brand()

                elif choice == 8:
                    self.car_list.add_car()

                elif choice == 9:
                    self.car_list.remove_car()

                elif choice == 10:
                    self.car_list.update_car()

                elif choice == 11:
                    self.car_list.save_to_file("Car.txt")

                elif choice == 12:
                    print('Thoát')
                    return True
                else:
                    print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            except Exception as e:
                print(f"Lỗi: {e}")
if __name__ == "__main__":
    program = Program()
    program.main()
   