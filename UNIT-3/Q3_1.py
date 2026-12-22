# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 3
# Question Number: 3.1

from decimal import Decimal, InvalidOperation


class BankAccount:
    total_accounts = 0
    interest_rate = Decimal("4.0")

    def __init__(self, number, owner):
        if not self.validate_account_number(number):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_number = number
        self.owner = owner
        self.__balance = Decimal("0.00")
        self.transactions = []
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def validate_account_number(number):
        return number.isascii() and number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if not rate.is_finite() or not 0 <= rate <= 100:
            raise ValueError("Enter a rate between 0 and 100.")
        cls.interest_rate = rate

    @staticmethod
    def valid_amount(amount):
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Amount must be positive.")
        amount = amount.quantize(Decimal("0.01"))
        if amount <= 0:
            raise ValueError("Amount is too small.")
        return amount

    def deposit(self, amount):
        amount = self.valid_amount(amount)
        self.__balance += amount
        self.transactions.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        amount = self.valid_amount(amount)
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        self.transactions.append(f"Withdrew {amount:.2f}")

    def transfer(self, target, amount):
        amount = self.valid_amount(amount)
        if target is self:
            raise ValueError("Choose a different account.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        target.__balance += amount
        self.transactions.append(f"Transferred {amount:.2f} to {target._account_number}")
        target.transactions.append(f"Received {amount:.2f} from {self._account_number}")


def main():
    accounts = {}
    while True:
        print("\n1. Create  2. Deposit  3. Withdraw  4. Transfer")
        print("5. Account details  6. Update interest rate  7. List accounts  0. Exit")
        choice = input("Choice: ")
        if choice == "0":
            break
        try:
            if choice == "1":
                number = input("Account number: ")
                if number in accounts:
                    raise ValueError("Account already exists.")
                accounts[number] = BankAccount(number, input("Owner: "))
                print("Account created.")
            elif choice in ("2", "3", "4", "5"):
                account = accounts[input("Account number: ")]
                if choice == "2":
                    account.deposit(Decimal(input("Amount: ")))
                elif choice == "3":
                    account.withdraw(Decimal(input("Amount: ")))
                elif choice == "4":
                    target = accounts[input("Receiver account: ")]
                    account.transfer(target, Decimal(input("Amount: ")))
                else:
                    print("Owner:", account.owner)
                    for transaction in account.transactions:
                        print(transaction)
                print("Balance:", f"{account.balance:.2f}")
            elif choice == "6":
                BankAccount.update_interest_rate(Decimal(input("New annual rate (%): ")))
                print("Updated rate:", BankAccount.interest_rate, "%")
            elif choice == "7":
                print("Total accounts:", BankAccount.total_accounts)
                print("Interest rate:", BankAccount.interest_rate, "%")
                for number, account in accounts.items():
                    print(number, account.owner, f"{account.balance:.2f}")
            else:
                print("Invalid choice.")
        except KeyError:
            print("Account not found.")
        except (ValueError, InvalidOperation) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
