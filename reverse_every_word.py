sentence = "This is a sentence"

words_list = sentence.split()
print(words_list)
reversed_words=""

for word in words_list:
    rev = ""
    for char in word:
        rev= char +rev
    reversed_words=reversed_words+rev+" "

print(reversed_words)

