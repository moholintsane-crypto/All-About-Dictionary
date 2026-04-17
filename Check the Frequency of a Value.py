from collections import Counter

# Sample data (list of items)
data_text = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple', 'grape']


# Method 1: Get or Count frequency of ALL items
word_frequency_counts = Counter(data_text)
print(f"All Word Frequencies: {dict(word_frequency_counts)}")

# Method 2: Check frequency of a SPECIFIC value
target_value = 'apple'
count = data_text.count(target_value)
print(f"The value '{target_value}' appears {word_frequency_counts[target_value]} times.")

# Method 3: Get the most common items
print(f"Top (4) items: {word_frequency_counts.most_common(4)}")

numbers = [1, 2, 2, 3, 3, 3, 4, 4]
num_counts = Counter(numbers)
print(f"All Number Frequencies: {num_counts}")