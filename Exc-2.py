try:
    n = int(input("Enter number of elements: "))
    
    if n <= 0:
        print("List is empty.")
    else:
        nums = []
        for i in range(n):
            nums.append(int(input(f"Enter element {i+1}: ")))

        print("List:", nums)
        print("First 3 elements:", nums[:3])
        print("Last 3 elements:", nums[-3:])
        print("Every 2nd element:", nums[::2])
        print("Reversed list:", nums[::-1])
        print("Middle elements:", nums[1:-1])

except ValueError:
    print("Invalid input! Please enter integers only.")
