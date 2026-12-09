class BankError(Exception):
    pass

class InsufficientFundsError(BankError):
    pass

class InvalidAmountError(BankError):
    pass

class AccountNotFoundError(BankError):
    pass

class AccountExistsError(BankError):
    pass

# Bank Class

class Bank:

    def __init__(self):
        self.accounts = {}

    def create_account(self, acc, balance):
        if acc in self.accounts:
            raise AccountExistsError("Account already exists")

        if balance <0:
            raise InvalidAmountError("Negative balance not allowed")

        self.accounts[acc] = balance
        print("Account created successfully!")

    #Deposit Money
    def deposit(self, acc, amount):
        if acc not in self.accounts:
            raise AccountNotFoundError("Account not found")

        if amount <=0:
            raise InvalidAmountError("Amount must be positive")

        self.accounts[acc] +=amount
        print("Deposit successful!")

    #Withdraw Money
    def withdraw(self, acc, amount):
        if acc not in self.accounts:
            raise AccountNotFoundError("Account not found")

        if amount <=0:
            raise InvalidAmountError("Amount must be positive")

        if amount > self.accounts[acc]:
            raise InsufficientFundsError("Insufficient balance")

        self.accounts[acc] -=amount
        print("Withdrawal successful!")

#check balance
def check_balance(self, acc):
    if acc not in self.accounts:
        raise AccountNotFoundError("Account not found")

    print("Available Balance: ", self.accounts[acc])        


bank = Bank()

while True:
    print("\n--- Banking Menu ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Choose option: ").strip()

    if choice == "5":
        print("Thank you! Goodbye.")
        break

    try:
        if choice == "1":
            acc = input("Account number : ").strip()
            amt = float(input("Initial deposit: "))
            bank.create_account(acc, amt)
        elif choice == "2":
            acc = input("Accout number: ").strip()
            amt = float(input("Amount to deposit: "))
            bank.deposit(acc, amt)

        elif choice == "3":
            acc = input('Account number: ').strip()
            amt = float(input("Amount to withdraw: "))
            bank.withdraw(acc, amt)

        elif choice == "4":
            acc = input("Account number: ").strip()
            print("Balance: ",bank.get_balance(acc))

        else:
            print("Invalid option, 1 to 5 between you choose.")

    except ValueError:
        print("Error: print your real one amount.")
    except InsufficientFundsError as e:
        print("Error: ",e)
    except (InvalidAmountError, AccountNotFoundError, AccountExistsError) as e:
        print("Error: ",e)
    except BankError as e:
        print("Banking Error: ", e)
    except Exception as e:    
        print("Unexpected error: ",e)
    else:
        print("Operation completed successfully.")

    finally:
        print("Transaction process completed")    
                                    

