ef showCharts():
    df = pd.read_csv("expenses.csv")
    if df.empty:
        return None
    
    df['Date'] = pd.to_datetime(df['Date'], format = '%d-%m-%Y', dayfirst = True)
    categorywise = df.groupby("Category")['Amount'].sum()

#pie chart 
    plt.figure()
    plt.pie(categorywise, labels = categorywise.index, autoct = "%1.1f%%")
    plt.title("Category-wise Expense Distribution")
    plt.show()

#bar chart 
    plt.figure()
    plt.bar(categorywise.index, categorywise.values)
    plt.title("Category-wise Spending")
    plt.xlabel("Category")
    plt.ylable("Total Spending")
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

