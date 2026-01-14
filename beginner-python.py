""""

✅ Project 1: Favorite Movie List
Practice lists, input, and string basics.

"""

movie_1= input("What is your first favorite movie?=>")
movie_2= input("What is your second favorite movie?=>")
movie_3= input("What is your third favorite movie?=>")

movie_list=[movie_1,movie_2,movie_3]
first_movie=movie_list[0]
last_movie= movie_list[-1]
count=len(movie_list)

print("Movie List =>",movie_list)
print("First movie =>",first_movie)
print("Last movie =>",last_movie)
print("Count of movie =>",count)


""""

✅ Project 2: Age Check
Practice input, type conversion, and conditions.

"""


age=int(input("your age ="))

if age>18:
    print("Your are an adult.")
else:
    print("You are not adult.")

def calculate_age(year):
    return 2025-year

year=int(input("Birth year ="))
new_age=calculate_age(year)

print(f"Your age is {new_age} ")




""""

✅ Project 3: Word Analysis Tool
Practice string methods, loops, conditions, lists, and sets.

"""

sentence=input("Please, enter your sentence...")
list_wordds=sentence.split()
char_count=0
word_count=len(list_wordds)
unique_words=set(list_wordds)
longest_word=""

for word in list_wordds:
    char_count +=len(word)

    if len(word)>len(list_wordds):
        longest_word=word

print("Character count (excluding spaces):", char_count)
print("Word count:", word_count)
print("Unique words:", unique_words)
print("Longest word:", longest_word)


""""

✅ Project 4: Mini Market Basket
Practice dictionaries and loops.

"""


products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

product_1=input("your first product :")

product_2=input("your second product :")

product_3=input("your third product :")

product_list=[product_1,product_2,product_3]
total=products[product_1] + products[product_2] + products[product_3]

print("your products =>",product_list)
print("total=",total)



""""

✅ Project 5: Student Grading System
Practice dictionaries, lists, loops, and averages.

"""

students={}
highest_avarege=0
top_student=""

for i in range(3): # ogrenciler isimleri ve notleri alinir
    name= input("Enter student name: ")
    grades=[]

    for j in range(3):
        grade = float(input(f"Enter grade {j+1} for {name}: "))
        grades.append(grade)
    
    students[name]=grades

for student, grades in students.items():
     average = sum(grades) / len(grades)  #ortalama alinir
     print(f"{student}: {average:.2f}")

     if(average>highest_avarege): # top ogrenci bulunur
         highest_avarege= average
         top_student=student

print(f"{top_student} with an average of {highest_avarege:.2f}") 

""""

✅ Project 6: Mini Library Management System
Practice dictionaries, sets, loops, and string methods.

"""

library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Available"
}

borrowed_books = set()

while True:
    print("\n--- Library Menu ---")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    choice = input("Choose an option (1-5): ")

    # Add book
    if choice == "1": 
        book = input("Enter book name to add: ").strip().lower()

        if book in library:
            print("The book already exists.")
        else:
            library[book]="Available"
            print(" The book added in library.")
    
    # Borrow book
    elif choice == "2": 
        book = input("Enter book name to add: ").strip().lower()

        if book not in library:
            print(book,"-> the book not found.")
        elif library[book] =="Borrowed":
            print(book,"-> The book is already borrowed.")
        else:
            library[book]="Borrowed"
            borrowed_books.add(book)
            print("The book is succesfully borrowed.")

    # Return book
    elif choice == "3":
         book = input("Enter book name to add: ").strip().lower()

         if book not in borrowed_books:
             print("This book was not borrowed.")
         elif book not in library:
            print(book,"-> the book not found.")
         else:
             library[book]="Available"
             borrowed_books.remove(book)
             print("Book returned successfully.")

    # View All Books
    elif choice == "4":
        print("----- Library Books ------")
        for book, status in library.items():
            print(f"- {book.title()} : {status}")
        
        print(f"Total books => {len(library)}")
        print(f"Total borrowed books => {len(borrowed_books)}")
        print(f"Total available books => {len(library)- len(borrowed_books)}")

    # Exit
    elif choice == "5":
        print("Exiting Library System. Goodbye!")
        break

    else:
        print(" Invalid option. Please choose 1-5.")




            

