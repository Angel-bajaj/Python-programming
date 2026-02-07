shopping_list = []

while True:
    print("\n1.Add Item  2.Insert Item  3.Remove by Name  4.Remove by Index  5.View List  6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter item: ")
        shopping_list.append(item)

    elif choice == "2":
        item = input("Enter item: ")
        pos = int(input("Enter position: "))
        if 0 <= pos <= len(shopping_list):
            shopping_list.insert(pos, item)
        else:
            print("Invalid index")

    elif choice == "3":
        item = input("Enter item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
        else:
            print("Item not found")

    elif choice == "4":
        if shopping_list:
            pos = int(input("Enter index: "))
            if 0 <= pos < len(shopping_list):
                shopping_list.pop(pos)
            else:
                print("Invalid index")
        else:
            print("List is empty")

    elif choice == "5":
        print("Shopping List:", shopping_list)

    elif choice == "6":
        break

    else:
        print("Invalid choice")
