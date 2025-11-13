# Part B: Sorting Algorithms
#definig bubble sort function
def bubble_sort(names):
    n = len(names)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if names[j] > names[j + 1]:
                names[j], names[j + 1] = names[j + 1], names[j]
    return names

#defining insertion sort function
def insertion_sort(scores):
    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        while j >= 0 and key < scores[j]:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key
    return scores

#defining quick sort function
recursive_calls = 0
def quick_sort(prices):
    global recursive_calls
    recursive_calls += 1

    if len(prices) <= 1:
        return prices
    pivot = prices[len(prices) // 2]
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

#main function to run the program
def main():
    student_names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Choki", "Pema", "Sonam", "Kezang", "Kinley", "Tshering", "Ugyen", "Tandin", "Dema", "Yeshi"]
    test_scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 76, 85, 48, 93, 71, 89, 57, 80, 69, 60]
    book_prices = [450, 230, 678, 125, 890, 315, 275, 600, 410, 370, 495, 260, 720, 180, 540]

    while True:
        print("\n=== Sorting Algorithms Menu ===")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")

        choice = input("Enter your choice (1-4): ")
        if choice == '1':
            print(f"\nOriginal names: {student_names}")
            sorted_names = bubble_sort(student_names.copy())
            print(f"Sorted names: {sorted_names}")
        elif choice == '2':
            print(f"\nOriginal scores: {test_scores}")
            print("Performing Insertion Sort...")
            sorted_scores = insertion_sort(test_scores.copy())
            print(f"Sorted scores: {sorted_scores}")
            print("\nTop 5 Scores:")
            top_5 = sorted(sorted_scores, reverse=True)[:5]
            for i, score in enumerate(top_5, start=1):
                print(f"{i}. {score}")
        elif choice == '3':
            global recursive_calls
            recursive_calls = 0
            print(f"\nOriginal prices: {book_prices}")
            sorted_prices = quick_sort(book_prices.copy())
            print(f"Sorted prices: {sorted_prices}")
            print(f"Recursive calls made: {recursive_calls}")
        elif choice == '4':
            print("Thank You!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.")
        cont = input("\nWould you like to perform another sort? (y/n): ")
        if cont.lower() != 'y':
            print("Thank You!")
            break
if __name__ == "__main__":
    main()
