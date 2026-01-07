class Bank:
    acc_num:int
    name:str
    acc_type:str
    balance:int

    def set_bank(self,acc_num,name,acc_type,balance):
        self.acc_num=acc_num
        self.name=name
        self.acc_type=acc_type
        self.balance=balance


    def display(self):
        print(self.acc_num,self.name,self.acc_type,self.balance)

    def deposit(self, amount):
        self.balance += amount
        print(f"Amount {amount} credited. New balance: {self.balance}")
#f string is used to remove many "" and ,
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"Amount {amount} debited. New balance: {self.balance}")
    def get_balance(self):
        print(f"hai{self.name}your acc balance is {self.balance}")        



bank_instance1 = Bank()
bank_instance1.set_bank(12345678, "hari", "salary account", 23000)
bank_instance1.withdraw(5000)