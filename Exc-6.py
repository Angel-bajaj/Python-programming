try:
    n = int(input("Enter number of elements: "))
    
    if n <= 0:
        print("List is empty.")
    else:
        nums = []
        for i in range(n):
            nums.append(int(input(f"Enter element {i+1}: ")))
        
        unique = []
        for x in nums:
            if x not in unique:
                unique.append(x)

        print("Original list:", nums)
        print("Without duplicates:", unique)

except ValueError:
    print("Invalid input!")
