def is_palindome(word):
    # word = input()
    left = 0
    right = len(word)-1

    while left<right:
        if word[left]!=word[right]:
            return False

        left+=1
        right+=1
        return True

print(is_palindome("wonderland"))