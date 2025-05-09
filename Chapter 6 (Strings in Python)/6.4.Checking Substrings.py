sentence = "I love Python"
words = sentence.split()     # ['I', 'love', 'Python']

new_sentence = "-".join(words)  # 'I-love-Python'

if "love" in sentence:
    print("Found it!")
