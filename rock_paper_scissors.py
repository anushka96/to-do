import tkinter as tk
import random

# Emojis for fun UI
EMOJIS = {'Rock': '🪨', 'Paper': '📄', 'Scissors': '✂️'}
CHOICES = ['Rock', 'Paper', 'Scissors']

class RockPaperScissorsGame:
    def __init__(self, root):
        self._root = root
        self._root.title('Rock Paper Scissors Game 🎮')
        self._score_player = 0
        self._score_computer = 0
        self._setup_ui()

    def _setup_ui(self):
        # Title
        tk.Label(self._root, text='Rock Paper Scissors!', font=('Arial', 24, 'bold'), fg='purple').pack(pady=10)
        
        # Score
        self._score_label = tk.Label(self._root, text=self._get_score_text(), font=('Arial', 14), fg='blue')
        self._score_label.pack(pady=5)

        # Choices
        self._choice_frame = tk.Frame(self._root)
        self._choice_frame.pack(pady=10)
        for choice in CHOICES:
            btn = tk.Button(self._choice_frame, text=f"{EMOJIS[choice]} {choice}", font=('Arial', 16), width=12,
                            command=lambda c=choice: self._play_round(c))
            btn.pack(side=tk.LEFT, padx=10)

        # Result
        self._result_label = tk.Label(self._root, text='', font=('Arial', 16), fg='green')
        self._result_label.pack(pady=10)

        # Play again
        self._play_again_btn = tk.Button(self._root, text='Play Again', font=('Arial', 12), command=self._reset_result)
        self._play_again_btn.pack(pady=5)

    def _get_score_text(self):
        return f"You: {self._score_player}   Computer: {self._score_computer}"

    def _play_round(self, player_choice):
        computer_choice = random.choice(CHOICES)
        result = self._determine_winner(player_choice, computer_choice)
        msg = f"You chose {EMOJIS[player_choice]} {player_choice}\nComputer chose {EMOJIS[computer_choice]} {computer_choice}\n"
        if result == 'win':
            self._score_player += 1
            msg += "🎉 You win!"
        elif result == 'lose':
            self._score_computer += 1
            msg += "😢 You lose!"
        else:
            msg += "😎 It's a tie!"
        self._result_label.config(text=msg)
        self._score_label.config(text=self._get_score_text())

    def _determine_winner(self, player, computer):
        if player == computer:
            return 'tie'
        if (player == 'Rock' and computer == 'Scissors') or \
           (player == 'Paper' and computer == 'Rock') or \
           (player == 'Scissors' and computer == 'Paper'):
            return 'win'
        return 'lose'

    def _reset_result(self):
        self._result_label.config(text='')

if __name__ == '__main__':
    root = tk.Tk()
    app = RockPaperScissorsGame(root)
    root.mainloop()


# create a function that print the fibonacci sequence upto n numbers. This n is taken as input from the user.
def fibonacci_sequence(n):
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

# Creation of a simple GUI to take input from the user and display the Fibonacci sequence
class FibonacciApp:
    def __init__(self, root):
        self._root = root
        self._root.title('Fibonacci Sequence Generator')
        self._setup_ui()

    def _setup_ui(self):
        # Title
        tk.Label(self._root, text='Fibonacci Sequence Generator', font=('Arial', 20, 'bold'), fg='dark green').pack(pady=10)

        # Input field
        tk.Label(self._root, text='Enter the number of terms:', font=('Arial', 14)).pack(pady=5)
        self._entry = tk.Entry(self._root, font=('Arial', 14), width=10)
        self._entry.pack(pady=5)

        # Generate button
        tk.Button(self._root, text='Generate', font=('Arial', 12), command=self._generate_sequence).pack(pady=10)

        # Result display
        self._result_label = tk.Label(self._root, text='', font=('Arial', 12), fg='blue', wraplength=400, justify='left')
        self._result_label.pack(pady=10)

    def _generate_sequence(self):
        try:
            n = int(self._entry.get())
            if n < 0:
                raise ValueError("Number of terms must be non-negative.")
            sequence = fibonacci_sequence(n)
            self._result_label.config(text=f"Fibonacci Sequence:\n{', '.join(map(str, sequence))}")
        except ValueError as e:
            self._result_label.config(text=f"Error: {e}")

if __name__ == '__main__':
    root = tk.Tk()
    app = FibonacciApp(root)
    root.mainloop()



# create a function to sort n intergers in an array.
def sort_array(arr):
    """
    Sorts an array of integers in ascending order.

    Parameters:
    arr (list): List of integers to be sorted.

    Returns:
    list: Sorted list of integers.
    """
    return sorted(arr)

# Quick sort implementation with in-place space complexity
def quick_sort(arr, low, high):
    """
    Sorts an array of integers in ascending order using the quick sort algorithm.

    Parameters:
    arr (list): List of integers to be sorted.
    low (int): Starting index of the array/subarray.
    high (int): Ending index of the array/subarray.

    Returns:
    None: The array is sorted in place.
    """
    if low < high:
        # Partition the array and get the pivot index
        pi = partition(arr, low, high)

        # Recursively sort elements before and after partition
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    """
    Partitions the array around a pivot element.

    Parameters:
    arr (list): List of integers to be partitioned.
    low (int): Starting index of the array/subarray.
    high (int): Ending index of the array/subarray.

    Returns:
    int: The index of the pivot element after partitioning.
    """
    pivot = arr[high]  # Choose the last element as the pivot
    i = low - 1  # Index of the smaller element

    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            # Swap elements
            arr[i], arr[j] = arr[j], arr[i]

    # Place the pivot element in the correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# Example usage
if __name__ == '__main__':
    numbers = [34, 7, 23, 32, 5, 62]
    print("Original array:", numbers)
    quick_sort(numbers, 0, len(numbers) - 1)
    print("Sorted array:", numbers)


