print ("Learn Git Hub with Python")

class Employee:
    emp=[]
    def __init__(self, name, id,acc_balance):
        self.name = name
        self.id = id
        self.acc_balance = acc_balance
        Employee.emp.append(self)
        
    def display(self):
        print("Name:", self.name)
        print("ID:", self.id)
        print("Account Balance:", self.acc_balance)

    def update_balance(self, amount):
        self.acc_balance += amount

    def withdraw_balance(self, amount):
        if amount <= self.acc_balance:
            self.acc_balance -= amount
        else:
            print("Insufficient balance")

    def get_balance(self):
        print("Current Account Balance:", self.acc_balance)
    def __str__(self):
        return f"Employee(Name: {self.name}, ID: {self.id}, Account Balance: {self.acc_balance})"
    def addnewemployee(self, name, id, acc_balance):
        Employee.emp.append(self)
        return f'Employee({name}, {id}, {acc_balance})'
    def search_employee(self, emp_list, id):
        for emp in emp_list:
            if emp.id == id :
                return f'Employee({emp.name}, {emp.id}, {emp.acc_balance})'
        return None
    def all_employees(self):
        getall =[str(emp) for emp in Employee.emp]
        for emp in getall:
            print(emp)
emp1 = Employee("Mahipal Singh Deora", 123, 10000)
emp1.display()
# Withdraw_amount=int(input("Enter the amount to withdraw: "))
# emp1.withdraw_balance(Withdraw_amount)
emp2 = Employee("Rohit Kumar", 124, 15000)
# emp1.addnewemployee("Rohit Kumar", 124, 15000)
# deposit_amount=int(input("Enter the amount to deposit: "))
# emp1.update_balance(deposit_amount)
emp1.all_employees()
