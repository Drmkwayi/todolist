notes = []

for i in range(5):
    note = input("Enter note" + str(i + 1) + ": ")
    notes.append(note)

print("\nWELCOME TO YOUR NOTES APP\n"
      "============================\n")

for i in range(len(notes)):
    print(str(i + 1) + ". " + notes[i])