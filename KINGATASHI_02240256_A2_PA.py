
# Part A: Searching Algorithms
def linear_search(student_ids, target):
    comparisons = 0
    for i in range(len(student_ids)):
        comparisons += 1
        if student_ids[i] == target:
            return i + 1, comparisons
    return -1, comparisons

def binary_search(scores, target):
    left, right = 0, len(scores) - 1
    comparisons = 0
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if scores[mid] == target:
            return mid + 1, comparisons
        elif scores[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1, comparisons

def main():
    student_ids = [2240240, 2240241, 2240242, 2240243, 2240244,
                   2240245, 2240246, 2240247, 2240248, 2240249,
                   2240250, 2240251, 2240252, 2240253, 2240254,
                   2240255, 2240256, 2240257, 2240258, 2240259]
    scores = [35, 40, 43, 45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 99, 100, ]
    while True:
        print("\n=== Searching Algorithms Menu ===")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")
        choice = input("Enter your choice (1-3): ")
        if choice == '1':
            print(f"\nStudent IDs: {student_ids}")
            target = int(input("Enter Student ID : "))
            position, comparisons = linear_search(student_ids, target)
            if position != -1:
                print(f"Result: Student ID {target} found at position {position}")
            else:
                print(f"Result: Student ID {target} not found")
            print(f"Comparisons made: {comparisons}")
        elif choice == '2':
            print(f"\nSorted Scores: {scores}")
            target = int(input("Enter score : "))
            position, comparisons = binary_search(scores, target)
            if position != -1:
                print(f"Result: Score {target} found at position {position}")
            else:
                print(f"Result: Score {target} not found")
            print(f"Comparisons made: {comparisons}")
        elif choice == '3':
            print("Thank You!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 3.")
        cont = input("\nWould you like to perform another search? (y/n): ")
        if cont.lower() != 'y':
            print("Thank You!")
            break
if __name__ == "__main__":
    main()
