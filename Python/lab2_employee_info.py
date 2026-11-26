e_name= input("Enter Employee name: ")
print(f"Data type : {type(e_name)}")

e_id= int(input("Enter Employee ID: "))
print(f"Data type : {type(e_id)}")

e_salary=float(input("Enter Employee Salary: "))
print(f"Data type : {type(e_salary)}")

e_dep= input("Enter Employee Department: ")
print(f"Data type : {type(e_dep)}")

e_active_status=bool(input("Is the Employee active? (yes or no): "))
print(f"Data type : {type(e_active_status)}")

print("------Employee Details------")
print("Name:",e_name)
print("ID:",e_id)
print("Salary:",e_salary)
print("Department:",e_dep)
print("Active status:",e_active_status)