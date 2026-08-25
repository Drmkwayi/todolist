notes = []

print("Where do we start ?")
choice = input("Enter your choice: ")
print ("1. Add notes\n 2. View notes\n 3. Delete notes\n 4. Exit")
if choice == "1":
    print("You have chosen to add notes.")
    for i in range(5):
    note = input("Enter note" + str(i + 1) + ": ")
    notes.append(note)
elif choice == "2":
    print("You have chosen to view notes.")
    if len(notes) == 0:
        print("No notes available.")
elif choice == "3":
    print("You have chosen to delete notes.")
    if len(notes) == 0:
        print("No notes available to delete.")
    else:
        for i in range(len(notes)):
            print(str(i + 1) + ". " + notes[i])
        note_to_delete = int(input("Enter the number of the note you want to delete: "))
        if 1 <= note_to_delete <= len(notes):
            deleted_note = notes.pop(note_to_delete - 1)
            print(f"Deleted note: {deleted_note}")
        else:
            print("Invalid note number.")


print("\nWELCOME TO YOUR NOTES APP\n"
      "============================\n")

for i in range(len(notes)):
    print(str(i + 1) + ". " + notes[i])