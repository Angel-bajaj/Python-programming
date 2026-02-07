try:
    n = int(input("Enter number of marks: "))
    
    if n <= 0:
        print("List is empty.")
    else:
        marks = []
        for i in range(n):
            marks.append(int(input(f"Enter mark {i+1}: ")))

        top3_sorted = sorted(marks, reverse=True)[:3]

        copy_marks = marks.copy()
        copy_marks.sort(reverse=True)
        top3_sort = copy_marks[:3]

        print("Original list:", marks)
        print("Top 3 using sorted():", top3_sorted)
        print("Original list after sorted():", marks)
        print("Top 3 using sort() on copy:", top3_sort)
        print("Copied & mutated list:", copy_marks)

except ValueError:
    print("Invalid input!")
