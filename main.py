# Initialize sample data
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    # Display Menu
    print("\n" + "="*40)
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("="*40)
    print("[1] Xem chi tiet gio hang & Tinh tong tien")
    print("[2] Them san pham moi / Cong don so luong")
    print("[3] Cap nhat so luong cua mot san pham")
    print("[4] Xoa san pham khoi gio hang")
    print("[5] Thoat chuong trinh")
    print("-" * 40)
    
    choice = input("Moi ban chon chuc nang (1-5): ")

    # --- FUNCTION 1: View Cart Details ---
    if choice == '1':
        print("\n--- CHI TIET GIO HANG ---")
        print(f"{'STT':<5} | {'Mã SP':<6} | {'Tên Sản Phẩm':<22} | {'SL':<4} | {'Đơn Giá':<12} | {'Thành Tiền'}")
        print("-" * 75)
        
        total_quantity = 0
        total_price = 0
        
        for i in range(len(cart_items)):
            item = cart_items[i]
            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]
            
            subtotal = quantity * price
            total_quantity += quantity
            total_price += subtotal
            
            print(f"{i+1:<5} | {product_id:<6} | {product_name:<22} | {quantity:<4} | {price:<12,} | {subtotal:,}")
        
        print("-" * 75)
        print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"=> Tổng tiền cần thanh toán: {total_price:,} VND")

    # --- FUNCTION 2: Add New Product / Increase Quantity ---
    elif choice == '2':
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")
        
        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))
            
            # Validation: quantity and price must be valid
            if quantity <= 0 or price < 0:
                print("Lỗi: Số lượng phải lớn hơn 0 và đơn giá không được âm!")
            else:
                is_exist = False
                # Check if product_id already exists
                for item in cart_items:
                    if item[0] == product_id:
                        item[2] += quantity  # Add to existing quantity
                        is_exist = True
                        print("-> Đã cộng dồn số lượng cho sản phẩm có sẵn.")
                        break
                
                # If it does not exist, append new item to the list
                if not is_exist:
                    cart_items.append([product_id, product_name, quantity, price])
                    print("-> Đã thêm sản phẩm mới vào giỏ hàng.")
                    
        except ValueError:
            print("Lỗi: Số lượng và đơn giá phải là các con số hợp lệ!")

    # --- FUNCTION 3: Update Product Quantity ---
    elif choice == '3':
        product_id = input("Nhập mã sản phẩm cần cập nhật: ")
        is_exist = False
        
        for item in cart_items:
            if item[0] == product_id:
                is_exist = True
                try:
                    new_quantity = int(input("Nhập số lượng mới: "))
                    if new_quantity <= 0:
                        print("Lỗi: Số lượng cập nhật phải lớn hơn 0!")
                    else:
                        item[2] = new_quantity  # Overwrite with new quantity
                        print("-> Cập nhật số lượng thành công!")
                except ValueError:
                    print("Lỗi: Số lượng phải là số!")
                break
                
        if not is_exist:
            print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

    # --- FUNCTION 4: Delete Product from Cart ---
    elif choice == '4':
        product_id = input("Nhập mã sản phẩm cần xóa: ")
        is_exist = False
        
        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)  # Remove item from list
                is_exist = True
                print(f"-> Đã xóa thành công sản phẩm {product_id} khỏi giỏ.")
                break
                
        if not is_exist:
            print("Lỗi: Mã sản phẩm không tồn tại trong giỏ hàng.")

    # --- FUNCTION 5: Exit ---
    elif choice == '5':
        print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break

    # --- Menu Validation ---
    else:
        print("Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")