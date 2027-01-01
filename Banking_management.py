# ====================== BANKING MANAGEMENT ==========================
import os
from dotenv import load_dotenv
import mysql.connector as O
import pandas as pd

# Load database credentials from .env file
load_dotenv()

mydb = O.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    passwd=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME", "Bank"),
)
MY = mydb.cursor()


def AccInsert():
    print("_______________________________________________")
    L = []
    Accno = int(input("Enter the Account number: "))
    L.append(Accno)
    name = input("Enter the customer name: ")
    L.append(name)
    age = int(input("Enter Age of Customer: "))
    L.append(age)
    occup = input("Enter the Customer Occupation: ")
    L.append(occup)
    Address = input("Enter the Address of the Customer: ")
    L.append(Address)
    Mob = int(input("Enter the Mobile number: "))
    L.append(Mob)
    Aadharno = int(input("Enter the Aadhar number: "))
    L.append(Aadharno)
    Amt = float(input("Enter the Money Deposited: "))
    L.append(Amt)
    AccType = input("Enter the Account Type (Saving/RD/PPF/Current): ")
    L.append(AccType)
    cust = tuple(L)
    sql = (
        "INSERT INTO ACCOUNT "
        "(Accno, Name, Age, occup, Address, Mob, Aadharno, amt, AccType) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
    )
    MY.execute(sql, cust)
    mydb.commit()
    print("Account added successfully!")
    print("_______________________________________________")


def AccView():
    print("_______________________________________________")
    print("Select the search criteria")
    print("1. Acc no")
    print("2. Name")
    print("3. Mobile")
    print("4. Aadhar")
    print("5. View All")
    print("_______________________________________________")
    ch = int(input("Enter the choice: "))
    if ch == 1:
        s = int(input("Enter ACC no: "))
        sql = "SELECT * FROM account WHERE Accno=%s"
        MY.execute(sql, (s,))
    elif ch == 2:
        s = input("Enter Name: ")
        sql = "SELECT * FROM account WHERE Name=%s"
        MY.execute(sql, (s,))
    elif ch == 3:
        s = int(input("Enter Mobile No: "))
        sql = "SELECT * FROM account WHERE Mob=%s"
        MY.execute(sql, (s,))
    elif ch == 4:
        s = input("Enter Aadhar: ")
        sql = "SELECT * FROM account WHERE Aadharno=%s"
        MY.execute(sql, (s,))
    elif ch == 5:
        sql = "SELECT * FROM account"
        MY.execute(sql)
    else:
        print("Invalid choice.")
        print("_______________________________________________")
        return

    res = MY.fetchall()
    print("The Customer details are as follows:")
    k = pd.DataFrame(
        res,
        columns=['AcNO', 'Name', 'Age', 'Occn', 'Add', 'Mob', 'Aadh', 'Amt', 'AccTy'],
    )
    print(k)
    print("_______________________________________________")


def AccDeposit():
    print("_______________________________________________")
    Accno = int(input("Enter the Account number: "))
    Amtdeposit = float(input("Enter the Amount to be deposited: "))
    month = input("Enter month of Salary: ")
    cust = (Accno, Amtdeposit, month)
    sql = "INSERT INTO amt (Accno, Amtdeposite, Month) VALUES (%s, %s, %s)"
    MY.execute(sql, cust)
    mydb.commit()
    print("Deposit recorded successfully!")
    print("_______________________________________________")


def accView():
    print("_______________________________________________")
    print("Please enter the details to view the Money details")
    Accno = int(input("Enter the Account number of the Customer whose amount is to be viewed: "))

    sql = (
            "SELECT account.Accno, account.Name, account.Age, account.Occup, "
            "account.Address, account.Mob, account.Aadharno, account.amt, "
            "account.AccType, SUM(amt.Amtdeposite), amt.month "
            "FROM ACCOUNT "
            "JOIN amt ON ACCOUNT.Accno = amt.Accno "
            "WHERE ACCOUNT.Accno = %s "
            "GROUP BY ACCOUNT.Accno, amt.month"
        )
    MY.execute(sql, (Accno,))
    res = MY.fetchall()
    for x in res:
        print(x)
    print("_______________________________________________")


def closeAcc():
    print("_______________________________________________")
    Accno = int(input("Enter the Account number of the Customer to be closed: "))
    rl = (Accno,)
    MY.execute("DELETE FROM amt WHERE Accno=%s", rl)
    mydb.commit()
    MY.execute("DELETE FROM Account WHERE Accno=%s", rl)
    mydb.commit()
    print("Account closed successfully!")
    print("_______________________________________________")


# =================================================================
if __name__ == "__main__":
    runAgn = 'y'
    while runAgn.lower() == 'y':
        print("\n_______________________________________________")
        print("Welcome to banking management python with Mysql")
        print("Enter 1: To Add Customer")
        print("Enter 2: To View Customer")
        print("Enter 3: To Deposit Money")
        print("Enter 4: To Close Account")
        print("Enter 5: To View All Customer Details")
        print("_______________________________________________")
        try:
            userinput = int(input("Please Select An Above Option: "))
        except ValueError:
            exit("\nHy! That's Not A Number")
        else:
            print("\n")
            if userinput == 1:
                AccInsert()
            elif userinput == 2:
                AccView()
            elif userinput == 3:
                AccDeposit()
            elif userinput == 4:
                closeAcc()
            elif userinput == 5:
                accView()
            else:
                print("Enter correct choice...")
            runAgn = input("\nWant To Run Again y/n: ")