from datetime import datetime
import json
# create book_name for store book title.
book_name =[]
# create book_details for book history
book_details ={}

#read book title from book.txt
try:
    with open("book.txt","r") as name:
        book_name = name.read().splitlines()
except FileNotFoundError:
    print("book is not found")
    book_name = []

try:
    # #read book issue details from book.json     
    with open("book.json","r") as f:
        book_details = json.load(f)
except FileNotFoundError:
    print("Not any book issue.")
    book_details={}
#create add_book function for add book in over list
def add_book():
    global book_name
    
    # for add book first enter this password
    password = 11
    
    # add exception for valueerror
    try:
        password_enter= int(input("Enter your password :"))
    except ValueError:
        print("Enter password in only number")
    else:
        if password_enter == password:
            while True:
                book = input("Enter book name to add in book list : ")
                book_name.append(book)
                
                choice = input("press y for continu and press n for exit..")
                
                if choice.lower()== "n":
                    break
                
            # add book name in book.txt  
            write_txt()        
            
        else:
            print("Sorry! your password is incorrect...")
            
def write_txt():
    with open("book.txt","w") as f:
        for book in book_name:
            f.write(book +"\n")
            
            
# create display_book function for display all book in proper formet     
def display_book():
    # display all book and index
    for i in range(len(book_name)):
        print(f"({i+1}) {book_name[i]}")

# create issue_book function   
def issue_book():
    global book_name
    
    # display all book (function call)
    display_book()
    
    print("pls enter available book")
    choice = input("Enter book name of issue : ")
    
    # check your enter book name in over book_name list
    if choice in book_name:
        name = input("Enter your name : ")
         
        while True: 
            try:
                #enter issue date and conver proper formet
                issue_date_user=input("Enter issue date (DD-MM-YYYY):")
                issue_date = datetime.strptime(issue_date_user,"%d-%m-%Y")
                break
                
            except ValueError:
                print("Chack your date formate pls try agin!!")
        
        while True:
            try: 
                #enter return date and conver proper formet
                return_date_user = input("Enter return date (DD-MM-YYYY) :")
                return_date = datetime.strptime(return_date_user,"%d-%m-%Y")
                break
            except ValueError:
                print("Chack your date formate pls try agin!!")
        
             
         # stor data in dict
        book_details[name] = {
            "book": choice,
            "issue_date": issue_date.isoformat(),
            "return_date": return_date.isoformat()
        }
        
        # remove book name from book_name list
        book_name.remove(choice)
        
        write_txt()
        write_jeson()
            
    else:
        print("Sorry book dose not found!!")

# create write_jeson function for write all details in json file.       
def write_jeson():
    with open("book.json","w") as f:
        json.dump(book_details, f, default=str, indent=4)

# create return_book function for retun book details upadet       
def return_book():
    # for check book_details in any record store or not
    if len(book_details) > 0:
        print("------Book return and late fee------")
        
        cust_name=input("Enter your name : ")
        #check cust_name in over dictionary or not
        if cust_name not in book_details:
            print("Enter correct name , try again")
            return
           
        book_title = input("Enter your book title :")
        # check book_title in  over dictionary in cust_name["book_title"]
        if book_title != book_details[cust_name]["book"]:
            print("Enter correct title , pls try again")
            return
        
        # issue_date  and return_date import from book_details dictionary 
        issue_date = datetime.fromisoformat(book_details[cust_name]["issue_date"])
        return_date = datetime.fromisoformat(book_details[cust_name]["return_date"])

        # using datetime method find today date
        today_date = datetime.now()
        
        # calcuta late days
        late_days = (today_date -return_date).days
        
        # if late_day > 0 so clacuta late fee per day 10 r.s. 
        if late_days > 0:
            late_fee = late_days * 10
            print(f"you are {late_days} late and your total late fee is {late_fee}")
        else:
            print("No late fee!!, thank you")
        
        # generate recept   
        print("\n------ RECEIPT ------")
        print(f"Customer Name : {cust_name}")
        print(f"Book Title    : {book_title}")
        print(f"Issue Date    : {issue_date}")
        print(f"Return Day    : {return_date}")
        print(f"Today Date    : {today_date}")
        print(f"Late Days     : {late_days}")
        print(f"Late Fee      : Rs.{late_fee}")
        print("---------------------")
        
        #delete this recorde from over dictionary
        del book_details[cust_name]
        
        # return book add in over book_name list
        book_name.append(book_title)
        
        # write both file
        write_txt()
        write_jeson()
        
        print("Book return successfuly")
           
    else:
        print("Not any data in dict") 
          
               
while True:
    # menu
    print("-------------------")
    print("1. Add book")
    print("2. Display all book")
    print("3. Issue book")
    print("4. Return book")
    print("0. exit")
    print("-------------------")
    
    try:
        choice1 = int(input("Enter your choice in number : "))
    except ValueError:
        print("Enter number value..")
        break

    match choice1:
        case 1:
            add_book()
            
        case 2:
            display_book()
            
        case 3:
            issue_book()
            
        case 4:
            return_book()
            
        case 0:
            break