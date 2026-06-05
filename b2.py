product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]
def display_product(product_list):
    if not product_list:
        print("Danh sách hiện đang trống")
        return
    
    for product in product_list:
        new_list = product.split('-')
        print(f"Mã: {new_list[0]:<10} | Tên: {new_list[1]:<20} | Giá: {int(new_list[2]) :,} {'VND':<10}| Rating: {new_list[3]}*  ")

def sort_product_by_rating_asc(product_list):
    new_product_list = sorted(product_list,key = lambda x:(-float(x.split('-')[3]), int(x.split('-')[2])))
    for product in new_product_list:
        print(product)
def sum_money(product_list):
    total_price = sum(int(product.split('-')[2]) for product in product_list)
    print(f"Tổng doanh thu : {total_price :,} VND")

while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
""")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case '1':
                display_product(product_list)
            case '2':
                sort_product_by_rating_asc(product_list)
            case '3':
                sum_money(product_list)
            case '4':
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
                        