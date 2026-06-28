expenses=[
    {
     "category":"food",
     "amount":900
    },
    {
     "category":"travel",
     "amount":1600
    },
    {
     "category":"Laundry",
     "amount":400
    },
    {
     "category":"Entertainment",
     "amount":200
    },
    {
     "category":"shopping",
     "amount":2000
    },
    {
     "category":"medicine",
     "amount":500
    }
]
while True:
    print("=====Expense Tracker=======")
    print("1.Add Expenses\n2.view expenses\n3.search by category\n4.show total spending\n5.show highest expenses\n6.delete expenses\n7.lowest expenses")
    choice=(int(input("enter your choice:")))
    if choice==1:
        category=input("enter the category:")
        amount=int(input("enter the amount:"))
        expense={
            "category":category,
            "amount":amount
        }
        expenses.append(expense)
    elif choice==2:
        for expense in expenses:
            print("category=",expense["category"])
            print("amount=",expense["amount"])
    elif choice==3:
        search=input("enter the category:").upper()
        found=False
        for expense in expenses:
            if expense["category"].upper()==search:
                print("category=",expense["category"])
                print("amount=",expense["amount"])
                found=True
        if not found:
            print("category not found")
    elif choice==4:
        total=0
        for expense in expenses:
            total+=expense["amount"]
        print("total expenses is:",total)
    elif choice==5:
        highest=expenses[0]
        for expense in expenses:
            if highest["amount"]<expense["amount"]:
                highest=expense
        print("highest=",highest)
    elif choice==6:
        delete=input("enter teh category to delete:").upper()
        found=False
        for expense in expenses:
            if expense["category"].upper()==delete:
                expenses.remove(expense)
                found=True
                print("deleted successfully")
        if not found:
            print("not deleted")
    elif choice==7:
        lowest=expenses[0]
        for expense in expenses:
            if lowest["amount"]>expense["amount"]:
                lowest=expense
        print("lowest expenses is:",lowest)
    else:
        print("invalid choice")




                

