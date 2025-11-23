class ATM:
    def __init__(self):
        self.data = {
            "name": "",
            "mobile": "",
            "pin": "",
            "balance": 0,
            "history": []
        }

    def activate(self):
        print("First of all you have to activate or make a card")

        # ----- Name & Mobile -----
        while True:
            name = input("Enter your full name: ")
            mobile = input("Enter your Mobile number: ")

            if len(mobile) == 10 and mobile.isdigit():
                self.data["name"] = name
                self.data["mobile"] = mobile
                break
            else:
                print("Invalid mobile number, try again.")

        
        while True:
            pin = input("Enter 4 digit PIN: ")
            cpin = input("Re-enter PIN: ")

            if pin == cpin and len(pin) == 4 and pin.isdigit():
                self.data["pin"] = pin
                break
            else:
                print("PIN and Confirm PIN do not match!")

        
        while True:
            amt = int(input("Enter initial deposit (min = 1000₹): "))
            if amt >= 1000:
                self.data["balance"] = amt
                self.data["history"].append(f"Initial deposit: ₹{amt}")
                print("Card activation successful!\n")
                break
            else:
                print("Minimum 1000₹ required")

    def check_pin(self):
        p = input("Enter your PIN: ")
        return p == self.data["pin"]

    def deposit(self):
        if not self.check_pin():
            print("Wrong PIN")
            return

        amt = int(input("Enter amount to deposit: "))
        self.data["balance"] += amt
        self.data["history"].append(f"Deposited: ₹{amt}")
        print("Deposit Successful\n")

    def withdraw(self):
        if not self.check_pin():
            print("Wrong PIN")
            return

        amt = int(input("Enter amount to withdraw: "))

        # transaction charges
        if amt <= 1000:
            charge = 0
        elif amt <= 20000:
            charge = 100
        elif amt <= 100000:
            charge = 1000
        else:
            charge = 2000

        total = amt + charge

        if total > self.data["balance"]:
            print("Insufficient Balance")
            return

        self.data["balance"] -= total
        self.data["history"].append(f"Withdrawn: ₹{amt}, Charge: ₹{charge}")
        print("Withdrawal Successful\n")

    def check_balance(self):
        if not self.check_pin():
            print("Wrong PIN")
            return
        print("Balance:", self.data["balance"], "\n")

    def show_history(self):
        if not self.check_pin():
            print("Wrong PIN")
            return
        print("\n=== Last 10 Transactions ===")
        for h in self.data["history"][-10:]:
            print(h)
        print()

    def change_pin(self):
        if not self.check_pin():
            print("Wrong PIN")
            return

        new_pin = input("Enter new PIN: ")
        if len(new_pin) == 4 and new_pin.isdigit():
            self.data["pin"] = new_pin
            print("PIN changed successfully!")
        else:
            print("Invalid PIN format!")

    def menu(self):

        while True:
            print("""
                        ===== ATM MENU =====
                        1. Change PIN
                        2. Deposit Money
                        3. Withdraw Money
                        4. Check Balance
                        5. View Last 10 Transactions
                        6. Exit
""")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                self.change_pin()
            elif choice == 2:
                self.deposit()
            elif choice == 3:
                self.withdraw()
            elif choice == 4:
                self.check_balance()
            elif choice == 5:
                self.show_history()
            elif choice == 6:
                print("Thank you for using ATM!")
                break
            else:
                print("Invalid choice, try again.")

    def start(self):
        self.activate()
        self.menu()


atm = ATM()
atm.start()
