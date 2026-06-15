atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print("----- số dư tài khoảng -----")
    print(f"tài khoảng của bạn {user_account_balance}")
    print(f"tiền mặt trong atm: {atm_vault_balance}")

def deposit_money(amount):
    global atm_vault_balance
    global user_account_balance

    atm_vault_balance+=amount
    user_account_balance+=amount

def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT"

    if amount % 50000 != 0:
        return "INVALID_MULTIPLE"

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return "OK"
    
def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense


while True:
    print("============= SMART ATM =============")
    print("1. Xem số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Kết thúc giao dịch")
    print("=====================================")

    choice = input("Vui lòng chọn giao dịch (1-4): ")
    if choice not in ["1","2","3","4"]:
        print("ngập lại choice !")
        continue
    if choice == "1":
        display_balances()

    elif choice =="2":
        import_money= float(input("nhập vào số tiền muốn nạp; "))
        if import_money <0 :
            print("lhong duco be hon 0!!")
            continue
        deposit_money(import_money)
        print(f"giao dịch thành công số dư hiện tại :{user_account_balance}")

    elif choice == "3":
        rut_tien = int(input("Nhập số tiền cần rút: "))

        result = check_withdrawal_rules(rut_tien)

        if result == "INVALID_AMOUNT":
            print("Số tiền không hợp lệ.")

        elif result == "INVALID_MULTIPLE":
            print("Số tiền rút phải là bội số của 50,000.")

        elif result == "INSUFFICIENT_FUNDS":
            print("Tài khoản không đủ tiền.")

        elif result == "ATM_OUT_OF_CASH":
            print("Máy ATM không đủ tiền mặt.")

        else:
            fee = 1100
            total_deduction = rut_tien + fee

            execute_withdrawal(
                total_deduction,
                rut_tien
            )

        print("Giao dịch đang xử lý...")
        print(f"Phí giao dịch: {fee:,} VND")
        print(f"Bạn đã rút thành công {rut_tien:,} VND")
        print(
            f"Số dư tài khoản còn lại: "
            f"{user_account_balance:,} VND"
        )