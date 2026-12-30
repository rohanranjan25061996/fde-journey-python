from pathlib import Path
from uuid import uuid4

# UUID -> Universally Unique Identifier

BASE_DIR = Path(__file__).parent
NOTES_DIR = BASE_DIR / 'notes'
NOTES_DIR.mkdir(exist_ok=True)

# Create Note

def create_note():
    print("\n--- Create New Note ---")
    title = input("Enter note title: ").strip()
    content = input("Enter note content: ").strip()
    
    if not title or not content:
        print("Title and Content cannot be empty.")
        return
    note_id = str(uuid4())
    note_file = NOTES_DIR / f"{note_id}.txt"
    note_data = f"{title}\n{content}"
    note_file.write_text(note_data, encoding='utf-8')
    print("\nNote created successfully!")
    print(f"Note ID: {note_id}")

# View All Notes
def view_notes():
    print("\n-- All Notes --")
    
    note_files = list(NOTES_DIR.glob("*.txt"))
    
    if not note_files:
        print("No Notes found")
        return
    
    for index, note_file in enumerate(note_files, start=1):
        try:
            note_data = note_file.read_text(encoding='utf-8')
            lines = note_data.split("\n", 1)
            title = lines[0]
            content = lines[1] if len(lines) > 1 else ""
            note_id = note_file.stem
            
            print(f"\n{index}. {title}")
            print(f"  ID: {note_id}")
            print(f"  Content: {content}")
        except OSError as error:
            print(f"Could not read note: {error}")


# Search Notes

def search_notes():
    print("\n --- Search Notes ----")
    keyword = input("Enter Search Keyword: ").strip().lower()
    
    if not keyword:
        print("Search Keyword cannot be empty")
        return
    
    found = False
    
    for note_file in NOTES_DIR.glob("*.txt"):
        try:
            note_data = note_file.read_text(encoding='utf-8')
            if keyword in note_data.lower():
                lines = note_data.split("\n", 1)
                title = lines[0]
                note_id = note_file.stem
                
                print(f"\nTitle: {title}")
                print(f"ID: {note_id}")
                
                found = True
        except OSError as error:
            print(f"Could not search note: {error}")
        
        if not found:
            print(f"No Matching notes found")


# Delete Note

def delete_note():
    print("\n --- Delete Notes ----")
    
    note_id = input("Enter note ID: ").strip()
    
    if not note_id:
        print("Note ID cannot be empty")
        return
    
    note_file = NOTES_DIR / f"{note_id}.txt"
    
    if not note_file.is_file():
        print("Note not found")
        return
    
    confirmation = input("Are you sure you want to delete this note? (yes/no): ").strip().lower()
    if confirmation != "yes":
        print("Delete operation cancelled")
        return
    
    try:
        note_file.unlink()
        print("Note deleted successfully")
        
    except OSError as error:
        print(f"Could not delete note: {error}")


def main():
    while True:
        print("\n================================")
        print("       PYTHON NOTES MANAGER")
        print("================================")
        print("1. Create Note")
        print("2. View All Notes")
        print("3. Search Notes")
        print("4. Delete Note")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_note()

        elif choice == "2":
            view_notes()

        elif choice == "3":
            search_notes()

        elif choice == "4":
            delete_note()

        elif choice == "5":
            print("Thank you for using Notes Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()