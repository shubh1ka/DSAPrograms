sentence = "This is a test"

reversed_words=[]
for word in sentence.split():

    reverse_word=" "
    for char in word:
        # print(char)
        reverse_word= char+ reverse_word
    reversed_words.append(reverse_word)

print(" ".join(reversed_words))
