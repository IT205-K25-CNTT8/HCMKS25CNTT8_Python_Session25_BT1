class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = new_name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False

        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        return True

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


current_account = None

while True:
    print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Cập nhật Tên chủ tài khoản")
    print("5. Đổi phí giao dịch hệ thống")
    print("6. Thoát chương trình")
    print("==========================================")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("--- MỞ TÀI KHOẢN MỚI ---")
        while True:
            acc_num = input("Nhập số tài khoản 10 chữ số: ")
            if BankAccount.validate_account_number(acc_num):
                break
            print("Số tài khoản không hợp lệ!")
            print("Số tài khoản phải gồm đúng 10 chữ số.")

        name = input("Nhập tên chủ tài khoản: ")
        current_account = BankAccount(acc_num, name)

        print("Mở tài khoản thành công!")
        print(f"Số tài khoản: {acc_num}")
        print(f"Tên chủ tài khoản: {current_account.account_name}")

    elif choice == "2":
        if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        else:
            current_account.display_info()

    elif choice == "3":
        if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            continue

        print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
        print("1. Nạp tiền")
        print("2. Rút tiền")

        sub_choice = input("Chọn loại giao dịch (1-2): ")

        try:
            amount = int(input("Nhập số tiền giao dịch: "))
        except:
            print("Dữ liệu không hợp lệ")
            continue

        if sub_choice == "1":
            if current_account.deposit(amount):
                print(f"Số dư mới: {current_account.balance:,} VND")

        elif sub_choice == "2":
            if current_account.withdraw(amount):
                print(f"Số dư mới: {current_account.balance:,} VND")
            else:
                print(f"Số dư mới: {current_account.balance:,} VND")

    elif choice == "4":
        if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản")
            continue

        print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
        new_name = input("Nhập tên mới: ")
        old_name = current_account.account_name
        current_account.account_name = new_name

        if current_account.account_name != old_name:
            print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

    elif choice == "5":
        print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
        print(f"Phí hiện tại: {BankAccount.transaction_fee:,} VND")

        try:
            new_fee = int(input("Nhập phí giao dịch mới: "))
        except:
            print("Dữ liệu không hợp lệ")
            continue

        old_fee = BankAccount.transaction_fee
        BankAccount.update_transaction_fee(new_fee)

        if BankAccount.transaction_fee != old_fee:
            print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
        break

    else:
        print("Lựa chọn không hợp lệ!")