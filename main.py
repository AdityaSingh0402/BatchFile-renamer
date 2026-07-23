from renamer import FileRenamer

print("=" * 35)
print("BATCH FILE RENAMER")
print("=" * 35)

folder = input("Enter folder path: ")

renamer = FileRenamer(folder)

while True:

    print("\n1. Rename Files")
    print("2. Exit")

    choice = input("Choice: ")

    if choice == "1":

        prefix = input("Enter file prefix: ")

        renamer.rename_files(prefix)

    elif choice == "2":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
