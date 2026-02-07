try:
    n = int(input("Enter number of elements: "))
    
    if n <= 0:
        print("List is empty.")
    else:
        nums = []
        for i in range(n):
            nums.append(int(input(f"Enter element {i+1}: ")))
        
        odd_numbers = [x for x in nums if x % 2 != 0]

        print("Original list:", nums)
        print("Odd numbers:", odd_numbers)

except ValueError:
    print("Invalid input!")
