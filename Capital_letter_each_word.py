sentence="hello this is a test"

words = sentence.split()

new_word=""

for char in words:
   new_word=new_word+(char[0].upper())+char[1:]+" "

print(new_word)
