books=[
    {
        "title":"the alchemist",
        "author":"paulo coelho",
        "available":True
    },
    {
        "title":"the subtle art of not giving a f*ck",
        "author":"mark manson",
        "available":False
    },
    {
        "title":"end with us",
        "author":"collen hoover",
        "available":True
    },
    {
        "title":"the man called ove",
        "author":"fredrik beckman",
        "available":True
    },
    {
        "title":"the ugly love",
        "author":"collen hoover",
        "available":False
    }
]
while True:
    print("=======Library Management=======")
    print("1.Add Book\n2.View Books\n3.Search Book\n4.Borrow Book\n5.Return Book\n6.Delete Book\n7.Exit")
    choice=(int(input("enter your choice:")))
    if choice==1:
        title=(input("enter the title of the book:"))
        author=(input("enter teh author of the book:"))
        available=True
        book={
            "title":title,
            "author":author,
            "available":available
        }
        books.append(book)
    elif choice==2:
        for x in books:
            print("Title:", x["title"])
            print("Author:", x["author"])
            print("Available:", x["available"])
            print()
    elif choice==3:
        search_book=input("enter the book name:").lower()
        found=False
        for y in books:
            if y["title"].lower()==search_book:
                 print("Title:", y["title"])
                 print("Author:", y["author"])
                 print("Available:", y["available"])
                 found=True
        if not found:
            print("Book not found.")
    elif choice==4:
        borrow_book=(input("enter the book to borrow:")).lower()
        found=False
        for z in books:
            if z["title"].lower()==borrow_book:
                 if z["available"] is True:
                     z["available"] = False
                     print("Book borrowed successfully.")
                     found = True
        if not found:
            print("Book not found or not available for borrowing.")
    elif choice==5:
        return_book=input("enter the book to return:").lower()
        found=False
        for a in books:
            if a["title"].lower()==return_book:
                if a["available"] is False:
                    a["available"] = True
                    print("Book returned successfully.")
                    found = True
        if not found:
            print("Book not found or not borrowed.")
    elif choice==6:
        delete_book=input("enter the book to delete:").lower()
        found=False
        for b in books:
            if b["title"].lower()==delete_book:
                books.remove(b)
                print("Book deleted Successfully:")
                found=True
        if not found:
            print("Book not found.")
    elif choice==7:
        print("exit")
    else:
        print("invalid choice.")