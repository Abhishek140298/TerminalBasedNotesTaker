#os is the Python inbuilt module that helps yur python app to interact with the Operating System
#os have different functionalities like
#os.path.exists("notes.txt"),os.mkdir("myfolder")
#os.listdir() os.getcwd()
#os.remove("file.txt")


import os

FILE_NAME = "notes.txt"

# Ensure file exists
def initialize_file():
    if not os.path.exists(FILE_NAME):        # if not says that the file does not exists
        with open(FILE_NAME, "w") as f:

            #with helps file and closes automatically ,prevents memory leaks
            pass #👉 "Do nothing."
            #Does nothing at all
            #No output, no effect, just moves to the next line.

def add_note():
    note = input("\nEnter your note: ").strip()
    if note == "":
        print("⚠ Note cannot be empty!")
        return
    
    with open(FILE_NAME, "a") as file:
        file.write(note + "\n")
    
    print("✅ Note added successfully!")

def view_notes():
    print("\n📒 Your Notes:")
    print("--------------------------")
    
    with open(FILE_NAME, "r") as file:
        notes = file.readlines()
    #In Python, len() is a built-in function that returns the length of an object.
    if len(notes) == 0:
        print("No notes found! Add a note first.")
        return
    
    for i, note in enumerate(notes, start=1):
        #In Python, enumerate() is a built-in function that adds a counter (index) to an iterable (like a list, tuple, or string) and returns it as an enumerate object.
#It’s commonly used in loops when you want both the index and the value.

        print(f"{i}. {note.strip()}")

def delete_note():
    view_notes()
    
    with open(FILE_NAME, "r") as file:
        notes = file.readlines()

    if len(notes) == 0:
        return
    
    try:
        index = int(input("\nEnter note number to delete: "))
        if index < 1 or index > len(notes):
            print("⚠ Invalid note number!")
            return
    except ValueError:
        print("⚠ Please enter a valid number!")
        return

    removed = notes.pop(index - 1)
    
    # Rewrite all notes back
    with open(FILE_NAME, "w") as file:
        file.writelines(notes)

    print(f"🗑 Deleted note: {removed.strip()}")

def show_menu():
    print("\n========= Notes App =========")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Delete Note")
    print("4. Exit")
    print("=============================")

def main():
    initialize_file()
    
    while True:
        show_menu()
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            delete_note()
        elif choice == "4":
            print("👋 Exiting Notes App... Goodbye!")
            break
        else:
            print("⚠ Invalid choice! Please enter 1-4.")

#Every Python file (module) has a special built-in variable called __name__.
if __name__ == "__main__":
    main()
