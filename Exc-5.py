try:
    n = int(input("Enter number of elements: "))
    
    if n <= 0:
        print("List is empty.")
    else:
        nums = []
        for i in range(n):
            nums.append(int(input(f"Enter element {i+1}: ")))
        
        threshold = int(input("Enter threshold: "))
        
        squares_even = [x*x for x in nums if x % 2 == 0]
        greater_than_threshold = [x for x in nums if x > threshold]

        print("List:", nums)
        print("Squares of even numbers:", squares_even)
        print("Numbers greater than threshold:", greater_than_threshold)

except ValueError:
    print("Invalid input!")
