saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
    """)

    choice = input("Chọn chức năng (1-7): ").strip()

    if choice == "1":
        if saving_accounts == []:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ tiết kiệm:")
            for index, account in enumerate(saving_accounts, start=1):
                print(f"{index}. Mã sổ: {account['account_id']:<8} | Khách hàng: {account['customer_name']:<15} | Số tiền gửi: {account['balance']:<11} | Kỳ hạn: {account['term_months']} tháng | Lãi suất: {account['interest_rate']}%/năm | Trạng thái: {account['status']}")
    
    elif choice == "2":
        id_new = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        if not id_new:
            print("Mã sổ tiết kiệm không được để trống!")
            continue
        
        is_duplicate = False
        for account in saving_accounts:
            if account["account_id"] == id_new:
                is_duplicate = True
                break
        if is_duplicate:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        name_new = input("Nhập tên khách hàng: ").strip()
        if not name_new:
            print("Tên khách hàng không được để trống")
            continue

        money_input = input("Nhập số tiền gửi: ").strip()
        if not money_input.isdigit() or int(money_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        money_new = int(money_input)
        term_input = input("Nhập kỳ hạn gửi theo tháng: ").strip()
        if not term_input.isdigit() or int(term_input) <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
            continue
        term_new = int(term_input)
        rate_input = input("Nhập lãi suất năm: ").strip()
        if not rate_input.replace('.', '', 1).isdigit() or float(rate_input) <= 0:
            print("Lãi suất không hợp lệ!")
            continue
        interest_rate_new = float(rate_input)

        status_new = "active"
        new_account = {
            "account_id" : id_new,
            "customer_name" : name_new,
            "balance" : money_new,
            "term_months" : term_new,
            "interest_rate" : interest_rate_new,
            "status" : status_new
        }
        saving_accounts.append(new_account)
        print(f"Mở sổ tiết kiệm {id_new} thành công!")

    elif choice == "3":
        id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        update = False
        
        for account in saving_accounts:
            if account["account_id"] == id:
                update = True
                
                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break
                
                name_update = input("Nhập tên khách hàng mới: ").strip()
                if not name_update:
                    print("Tên khách hàng không được để trống")
                    break
                
                money_input = input("Nhập số tiền gửi: ").strip()
                if not money_input.isdigit() or int(money_input) <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                money_update = int(money_input)
                
                term_input = input("Nhập kỳ hạn gửi theo tháng: ").strip()
                if not term_input.isdigit() or int(term_input) <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    break
                term_update = int(term_input)
                
                rate_input = input("Nhập lãi suất năm: ").strip()
                if not rate_input.replace('.', '', 1).isdigit() or float(rate_input) <= 0:
                    print("Lãi suất không hợp lệ!")
                    break
                interest_rate_update = float(rate_input)
                
                account["customer_name"] = name_update
                account["balance"] = money_update
                account["term_months"] = term_update
                account["interest_rate"] = interest_rate_update
                print(f"Cập nhật thông tin sổ {id} thành công!")

        if not update:
            print("Không tìm thấy mã sổ tiết kiệm")
    
    elif choice == "4":
        id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
        check = False
        for account in saving_accounts:
            if account["account_id"] == id:
                check = True
                if account["status"] == "closed":
                    print("Sổ tiết kiệm này đã được tất toán trước đó!")
                else:
                    account["status"] = "closed"
                    print(f"Tất toán thành công sổ tiết kiệm {id}!")
                break
        
        if not check:
            print("Không tìm thấy mã sổ tiết kiệm")
    
    elif choice == "5":
        id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        check = False
        
        for account in saving_accounts:
            if account["account_id"] == id:
                check = True 
                
                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                else:
                    interest = account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12
                    total_money = account["balance"] + interest
                    print(f"""
Tiền lãi dự kiến: {interest}
Tổng tiền nhận khi đến hạn: {total_money}
""")
                break
                
        if not check:
            print("Không tìm thấy mã sổ tiết kiệm")
    
    elif choice == "6":
        id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        check = False
        
        for account in saving_accounts:
            if account["account_id"] == id:
                check = True
                
                if account["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break
                
                months_input = input("Nhập số tháng thực gửi: ").strip()
                if not months_input.isdigit() or int(months_input) <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    break
                months_spent = int(months_input)
                
                if months_spent < account["term_months"]:
                    applied_rate = 0.5  
                    print("Khách hàng rút TRƯỚC HẠN.")
                else:
                    applied_rate = account["interest_rate"] 
                    print("Khách hàng rút ĐÚNG HOẶC QUÁ HẠN.")
                
                interest_received = account["balance"] * applied_rate / 100 * months_spent / 12
                total_received = account["balance"] + interest_received
                
                print(f"Lãi suất áp dụng: {applied_rate}%/năm")
                print(f"Tiền lãi thực nhận: {interest_received}")
                print(f"Tổng tiền thực nhận: {total_received}")
                break
                
        if not check:
            print("Không tìm thấy mã sổ tiết kiệm")
    
    elif choice == "7":
        print('Thoát chương trình.')
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")