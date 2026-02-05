sentence = input ("Enter a sentence:")
words = sentence.split()
countofwords = len(words)
longest_word = ""
for word in words:
  if len(word) > len(longest_word):
    longest_word=word
uppercase = sentence.upper()
lowercase = sentence.lower()
titlecase = sentence.title()
reversed_string = sentence[::-1]
print(
    "Reversed:",reversed_string + "\n"
    "Uppercase:",uppercase + "\n"
    "Lowercase:",lowercase + "\n"
    "Title case:",titlecase + "\n"
    "Longest Word:",longest_word + "\n"
    "Total words:", countofwords)