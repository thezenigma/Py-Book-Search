import requests as rs
from uuid import uuid4

def search_book(book_name, no_of_results = 5):
    res_count = 0
    formatted_name = book_name.replace(" ", "%20")
    url = f"https://gutendex.com/books?search={formatted_name}&sort=popular"
    req = rs.get(url)
    if req.status_code == 200:
        resp = req.json()
        books = []
        for i in resp["results"]:
            book = {}
            book["title"] = i.get("title", 0)
            authors = i.get("authors", 0)
            book["author_names"] = []
            for j in authors:
                if(j["name"] != ""):
                    book["author_names"].append(j["name"])
            book["summaries"] = i.get("summaries", "N/A")
            book["languages"] = i.get("languages", "N/A")
            book["download_link"] = i.get("formats", 0).get("text/plain; charset=utf-8", 0)
            book["download_count"] = i["download_count"]
            books.append(book)
            res_count += 1
            print(f"ResCount: {res_count}")
            if res_count >= no_of_results:
                break
        return books 
    else:
        print(req.status_code)  

def create_session():
    with open("sessions.txt", "a") as file:
        uuid = str(uuid4())
        print("Writing uuid")
        file.write(f"{uuid}\n")
        print("Written uuid")
        return uuid

def find_session(session_id):
    try:
        with open("sessions.txt", "r") as file:
            for line in file:
                sess_id = line.strip("\n")
                if sess_id == session_id:
                    return True
        return False    
    except FileNotFoundError:
        print("No sessions exists yet!")                    
            

def login(user_name, password):
    try:
        with open("users.txt", "r") as file:
                file.seek(0)
                for line in file:
                    u_name, u_password = line.strip("\n").split(sep= ", ")
                    if u_name == user_name and password == u_password:
                        print(f"Welcome {u_name}")
                        uuid = create_session()
                        return uuid
                    else:
                        print("Invalid Credentials")
                        return None
                        
    except FileNotFoundError:
        print("Invalid Operation")
        return None                     

def logout(session_id):
    print("Entered Logout")
    with open("sessions.txt", "r+") as file:
        data = file.read()
        dataarr = data.split("\n")
        dataarr.remove(session_id)
        file.seek(0)
        file.truncate()
        for dat in dataarr:
            file.write(dat)
    
        


def sign_up(new_user_name, new_password):
    with open("users.txt", "a+") as file:
        file.seek(0)
        for line in file:
            u_name= line.split(sep= ", ")
            if u_name[0] == new_user_name:
                print("Nice try! A user already exists try again!")
                return None
        file.write(f"\n{new_user_name}, {new_password}")
        print("Welcome!")
        return create_session()

def show_results(book_details):
    print("Books found: ")
    for book in book_details:
        print(f"Book name: {book['title']}")
        for j in book['author_names']:
            print(f"{j}")
        print("Book Summary: ")
        for summary in book['summaries']:
            print(summary)
        print("Languages")
        for language in book['languages']:
            print(language)    
        print(f"Download Link: {book['download_link']}")
        print(f"Download Count: {book['download_count']}")
        print("------------------------------------------------------------------------------------------------------------------------")


def main():
    print("Welcome to the Book Search System!")
    isOn = True
    session = None
    while(isOn):
        print("Options: ")
        print("1. Search for a book")
        print("2. Sign in/ Sign up")
        print("3. Exit")
        print("----------------------------------------------------------------------------------------------------------------------------------------")
        try:
            option = int(input("Option: "))
        except ValueError:
            print("Please enter a valid value!")
            continue
        except TypeError:
            print("Please enter a number")
            continue    
        match option:
            case 1:
                if session != None and find_session(session_id=session):
                    book_name = input("Search: ")
                    no_of_results = input("No of results: ")
                    if book_name == "":
                        print("No books found")
                        continue
                    elif no_of_results == "":
                        print("Calling Book Search -- No of Results not mentioned")
                        book_details = search_book(book_name)
                        show_results(book_details)
                        continue
                    else:
                        try:
                            print("Calling Book Search -- No of Results given")
                            no_of_results = int(no_of_results)
                            book_details = search_book(book_name, no_of_results)
                            show_results(book_details)
                            continue
                        except TypeError:
                            print("No of results invalid")
                            print("Showing results with default max result of 5:")
                            book_details = search_book(book_name)
                            show_results(book_details)
                            continue
                            
                        book_details = search_book(book_name)
                        show_results(book_details)
                    continue            
                else:
                    print("Please login first!")

                    continue
            
            case 2:
                try:
                   response  = int(input("1. Sign up  2. Sign in : "))
                   if response == 1:
                       try:
                           name = input("Please enter your name: ")
                           if len(name) < 8:
                               print("Name needs to be atleast 8 characters!")
                               continue
                           password = input("Please enter a password: ")
                           if len(password) < 8:
                               print("Password needs to be atleast 8 characters!")
                               continue
                       except ValueError:
                            print("Please enter a proper name or password!")
                            continue 
                       session = sign_up(name, password)
                       print("Finished Registering Session")
                       continue
                   elif response == 2:
                        if session == None:
                            try:
                                name = input("Please enter your name: ")
                                if len(name) < 8:
                                    print("Name not written properly(8 characters needed)")
                                    continue
                                password = input("Please enter a password: ")
                                if len(password) < 8:
                                    print("Password not properly written!(8 characters needed)")
                                    continue
                            except ValueError:
                                    print("Please enter a proper name or password!")
                                    continue
                            session = login(name, password)
                            print("Finished Registering session")
                            continue
                        else:
                            print("Already Logged In")
                            continue    
                except TypeError:
                    print("Please try with the right type of response")
                    continue
                continue
            case 3:
                isOn = False
                print("See you soon!")
                print("session id: ", session)
                if session != None:
                    logout(session)
                continue
            case _:
                print("Invalid option! Please enter a valid option!")

if __name__ == "__main__":
    main()
