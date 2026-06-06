class Reverse:
    # 1. Constructor with a default value for the string 's'
    def __init__(self, s=""):
        self.s = s

    # 2. Method to reverse the string word by word
    def reverse_words(self):
        # Split the string into a list of words
        words = self.s.split()
        # Reverse the list of words
        reversed_list = words[::-1]
        # Join the words back together with spaces
        return " ".join(reversed_list)

# --- Using the Class ---

# 3. Take input from the user
user_input = input("Enter a sentence to reverse: ")

# 4. Create an object (instance) of the Reverse class, passing the input
rev_obj = Reverse(user_input)

# 5. Call the method and print the final result
result = rev_obj.reverse_words()
print("Reversed sentence:", result)