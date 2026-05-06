print ("Learn Git Hub with Python")

class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def display(self):
        print("Name:", self.name)
        print("ID:", self.id)

emp1 = Employee("Mahipal Singh Deora", 123)
emp1.display()
