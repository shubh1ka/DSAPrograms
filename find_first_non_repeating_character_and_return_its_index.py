#Input: "aabbcde" → Output: 4 (character 'c')

word = "aabcacc"
word_count={}

for i in  word:
    if i in word_count:
        word_count[i]+=1
    else:
        word_count[i]=1


for i in range(len(word)):
    if word_count[word[i]]==1:
        print("index of first non repeating char",i)
        break

