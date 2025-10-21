import os
def add_emp():
    emp_id=input('Enter Employee ID: ')
    name=input('Enter Employee Name: ')
    while 1:
        phno=input('Enter Phone Number')
        if len(phno)==10:
            break
        else:
            print('Invalid Phone number')
    salary=input('Salary')
    data=f"\nEmployee ID:{emp_id}\nEmployee Name: {name}\nEmployee Phone Number: {phno }\nEmployee salary:{salary}"

    with open(name,'w') as f1:

        f1.write(data)
        print('Added Successfully!')


def view_emp():
    vname=input('Enter name for View: ')
    if os.path.exists(vname):
        with open(vname,'r') as f:
            for x in f:
                print(x)
    else:
        print("The file does not exist")
def delete_emp():
    dname=input('Enter employee name')
    if os.path.exists(dname):
        os.remove(dname)
        print('-----Data Deleted!-----')
    else:
        print("The file does not exist")

def details():
    while True:
        print("1. Add Employee\n2. View All Employees\n3. Search Employee\n4. Update Employee\n5. Delete Employee\n6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_emp()
        elif choice == "2":
            view_emp()
        elif choice == "5":
            delete_emp()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")
details()