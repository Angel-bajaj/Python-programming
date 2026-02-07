try:
    n = int(input("Enter number of elements: "))
    
    if n <= 0:
        print("List is empty. No statistics to compute.")
    else:
        nums = []
        for i in range(n):
            value = int(input(f"Enter element {i+1}: "))
            nums.append(value)

        total_sum = sum(nums)
        average = total_sum / len(nums)
        minimum = min(nums)
        maximum = max(nums)

        print("\nList:", nums)
        print("Sum:", total_sum)
        print("Average:", average)
        print("Minimum:", minimum)
        print("Maximum:", maximum)

except ValueError:
    print("Invalid input! Please enter integers only.")
