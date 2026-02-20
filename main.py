#expense tracker project
import os 
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

filename = "expenses.csv"

if not os.path.exists(filename):
    with open(filename,"w") as file:
        file.write("Date,Category,Description,Amount\n")
    print("File is created successfully!!")
else:
    if os.path.getsize(filename) == 0:
         with open(filename,"w") as file:
          file.write("Date,Category,Description,Amount\n")
          print("File is created successfully!!")
    else:
        print("File already initillized!")

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter the category(food,travel, clothes, etc..)")
    description = input("Enter detail about the expense")
    try:
        amount = float(input("enter the amount: "))
        if amount <=0:
            print("Amount must be greater than 0")
            return None
    except ValueError:
        print("invalid amount entered!!")
        return None
    

    expenseDict = {
        "Date":date, 
        "Category": category,
        "Description":description,
        "Amount":amount
    }

    return expenseDict


def viewExpenses():
    df = pd.read_csv('expenses.csv')
    print("====EXPENSES LIST====")
    # print(df)
    for index , row  in df.iterrows():
        print(f"Date: {row['Date']} -> Category: {row['Category']} ->  Description: {row['Description']} -> Amount: {row['Amount']}")


def totalExpense():
    df = pd.read_csv("expenses.csv")
    print("====TOTAL EXPENSES TILL NOW====")
    total = np.sum(df['Amount'])
    print(total)
        
def summaryStats():
    df = pd.read_csv('expenses.csv')
    print("\n====SUMMARY====\n")
    totalspending = np.sum(df['Amount'])
    avgspending= np.mean(df['Amount'])
    maxspending = np.max(df['Amount'])

    print(f"total spending = {totalspending}")
    print(f"average spending = {avgspending}")
    print(f"maximum amount spend = {maxspending}")

    categoryspend = df.groupby('Category')['Amount'].sum()
    print("\n Category-wise Spending : ")
    print(categoryspend)


def showCharts():
    df = pd.read_csv("expenses.csv")
    if df.empty:
        return None
    

    
    
    df['Date'] = pd.to_datetime(df['Date'], format = '%d-%m-%Y', dayfirst = True)
    categorywise = df.groupby("Category")['Amount'].sum()

#pie chart 
    plt.figure()
    plt.pie(categorywise, labels = categorywise.index, autopct = "%1.1f%%")
    plt.title("Category-wise Expense Distribution")
    plt.show()

#bar chart 
    plt.figure()
    plt.bar(categorywise.index, categorywise.values)
    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Total Spending")
    plt.xticks(rotation = 45)
    plt.show()


#line chart
    dailyspend = df.groupby("Date")['Amount'].sum()
    plt.figure()
    plt.plot(dailyspend.index, dailyspend.values)
    plt.title("Daily Spending Trend")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.show()





        




while True:
    print("\n====MENU====")
    print("Press 1 for Adding a expense")
    print("press 2 for viewing the expenses")
    print("press 3 for viewing the total expense")
    print("press 4 for viewing summary")
    print("press 5 for showing charts")
    print("press 6 for exiting the menu")

    choice = input("enter your choice")
    if choice == "1":
        print("Add expense selected")
        dict1 =  add_expense()
        df = pd.DataFrame([dict1])
        df.to_csv("expenses.csv", mode = 'a', index = False, header = False)
       
    elif choice == "2":
        print("View Expenses Selected")
        viewExpenses()
    elif choice == '3':
        print("View the total expense")
        totalExpense()
    elif choice == "4":
        print("view Summary Selected ")
        summaryStats()
    elif choice == '5':
        print("View Charts Selected")
        showCharts()
    else: 
        break

        
    
