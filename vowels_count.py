#11. count vowels in a word

word="Hello"
vowels_lst=["a","e","i","o","u"]
# print(vowels_lst.split())

vow_count={}

for ch in word.lower():
    if ch in vowels_lst:
        if ch in vow_count:
            vow_count[ch] += 1
        else:
            vow_count[ch] = 1


print(vow_count)