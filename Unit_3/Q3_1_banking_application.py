# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    # class variables (shared by all accounts)
    bank_name = "Python National Bank"
    interest_rate = 3.5          # percent per year
    total_accounts = 0
    MIN_BALANCE = 500
    _next_number = 100001

    def __init__(self, holder, opening_balance=0):
        if opening_balance < BankAccount.MIN_BALANCE:
            raise ValueError(f"Opening balance must be at least Rs {BankAccount.MIN_BALANCE}")
        self.holder = holder
        self._acc_no = "PNB" + str(BankAccount._next_number)     # protected
        self.__balance = opening_balance                          # private
        self.history = []
        BankAccount._next_number += 1
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ----- helpers -----
    def _log(self, kind, amount, note=""):
        self.history.append((datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                             kind, amount, self.__balance, note))

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    # ----- operations -----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount, note=""):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        # overdraft protection: balance can't go below minimum balance
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            raise ValueError(f"Insufficient funds. You can withdraw at most "
                             f"Rs {self.__balance - BankAccount.MIN_BALANCE:.2f}")
        self.__balance -= amount
        self._log("WITHDRAW", amount, note)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account")
        self.withdraw(amount, note=f"to {other.acc_no}")
        other.__balance += amount        # name mangling works inside the same class
        other._log("TRANSFER IN", amount, f"from {self.acc_no}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12   # monthly
        self.__balance += interest
        self._log("INTEREST", round(interest, 2))
        return interest

    def statement(self):
        print(f"\nStatement for {self.holder} ({self.acc_no})")
        print(f"{'Date/Time':<21}{'Type':<13}{'Amount':>11}{'Balance':>12}  Note")
        print("-" * 68)
        for t, kind, amt, bal, note in self.history:
            print(f"{t:<21}{kind:<13}{amt:>11.2f}{bal:>12.2f}  {note}")

    @classmethod
    def set_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate can't be negative")
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_acc_no(acc_no):
        return len(acc_no) == 9 and acc_no.startswith("PNB") and acc_no[3:].isdigit()

    def __str__(self):
        return f"{self.acc_no} | {self.holder:<15} | Balance: Rs {self.__balance:,.2f}"


# --------------- CLI ---------------
accounts = {}


def find_account(prompt="Account number: "):
    acc_no = input(prompt).strip().upper()
    if not BankAccount.is_valid_acc_no(acc_no):
        print("Invalid account number format (expected like PNB100001).")
        return None
    if acc_no not in accounts:
        print("No such account.")
        return None
    return accounts[acc_no]


def read_amount():
    return float(input("Amount: Rs "))


def main():
    print(f"===== {BankAccount.bank_name} =====")
    while True:
        print("\n1. Open account      2. Deposit         3. Withdraw")
        print("4. Transfer          5. Balance enquiry 6. Mini statement")
        print("7. List all accounts 8. Change interest rate (admin)")
        print("9. Credit monthly interest to all      0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                name = input("Holder name: ").strip()
                bal = read_amount()
                acc = BankAccount(name, bal)
                accounts[acc.acc_no] = acc
                print("Account opened! Your account number is", acc.acc_no)
            elif ch == "2":
                acc = find_account()
                if acc:
                    acc.deposit(read_amount())
                    print("Deposited. New balance: Rs", round(acc.get_balance(), 2))
            elif ch == "3":
                acc = find_account()
                if acc:
                    acc.withdraw(read_amount())
                    print("Withdrawn. New balance: Rs", round(acc.get_balance(), 2))
            elif ch == "4":
                src = find_account("From account: ")
                dst = find_account("To account  : ") if src else None
                if src and dst:
                    src.transfer(dst, read_amount())
                    print("Transfer successful.")
            elif ch == "5":
                acc = find_account()
                if acc:
                    print(acc)
            elif ch == "6":
                acc = find_account()
                if acc:
                    acc.statement()
            elif ch == "7":
                print(f"Total accounts: {BankAccount.total_accounts} | "
                      f"Interest rate: {BankAccount.interest_rate}%")
                for acc in accounts.values():
                    print("  ", acc)
            elif ch == "8":
                BankAccount.set_interest_rate(float(input("New interest rate (%): ")))
                print("Interest rate updated to", BankAccount.interest_rate, "%")
            elif ch == "9":
                for acc in accounts.values():
                    print(f"  {acc.acc_no}: +Rs {acc.add_interest():.2f}")
            elif ch == "0":
                print("Thank you for banking with us.")
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
