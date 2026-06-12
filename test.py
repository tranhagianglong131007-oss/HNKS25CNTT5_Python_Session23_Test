import logging

from tabulate import tabulate

logging.basicConfig(
    filename="product_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]

def display_products(products):
    if len(products) == 0:
        print("Danh sách hiện đang trống")
        return
    else:
        print("STT| ID    | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")
        print(tabulate(products, headers="keys", tablefmt="github"))

def add_product(products):
    new_id = input("Nhập mã sản phẩm mới : ").strip().upper()
    for product in products:
        if product['product_id'] == new_id:
            print("Mã sản phẩm đã tồn tại")
            logging.warning(f"Duplicate product ID {new_id}")
            return

    new_name = input("Nhập tên sản phẩm: ").strip().title()
    
    while True:
        try:
            new_price = int(input("Nhập giá sản phẩm mới: "))
            if new_price < 0:
                print("Giá phải lớn hơn 0")
                continue
        except ValueError:
            print("Giá phải là số")
            logging.warning("Invalid price input")
            continue
        break
    
    while True:
        try:
            new_quantity = int(input("Nhập số lượng sản phẩm mới: "))
            if new_quantity < 0:
                print("Số lượng sản phẩm phải lớn hơn 0")
                continue
        except ValueError:
            print("Sản phẩm phải là số")
            logging.warning("Invalid price input")
            continue
        break
    
    products.append({
        "product_id": new_id,
        "product_name": new_name,
        "price": new_price,
        "quantity": new_quantity
    })
    print("Thêm sản phẩm thành công")
    logging.info(f"Added new product {new_id}")

def update_product(products):
    update_id = input("Nhập mã cần cập nhật: ").strip().upper()

    for product in products:
        if product["product_id"].upper() == update_id:
            product["product_name"] = input("Nhập tên mới: ")

            try:
                product["price"] = int(input("Nhập giá mới: "))
                product["quantity"] = int(input("Nhập số lượng mới: "))
                
            except ValueError:
                print("Giá và số lượng phải là số")
                return

            print("Cập nhật thành công")
            logging.info(f"Updated product {update_id}")
            return

    print("Không tìm thấy sản phẩm")
    logging.warning(f"Product {update_id} not found")
            

def main():
    while True:
        print("""  
        ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
        1. Hiển thị danh sách sản phẩm
        2. Thêm sản phẩm
        3. Cập nhật sản phẩm
        4. Thoát
""")
        choice = int(input("Nhập lựa chọn của bạn: "))
        match choice:
            case 1:
                display_products(product_db)
            case 2:
                add_product(product_db)
            case 3:
                update_product(product_db)
            case 4:
                print("Cảm ơn bạn đã sử dụng chương trình.")
                logging.info("System closed.")
                break

main()