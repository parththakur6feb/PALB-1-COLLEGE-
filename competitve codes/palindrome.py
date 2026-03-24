def check_palindrome(arr):
    for x in arr:
        s = str(x)
        if s == s[::-1]:
            continue
        else:
            return False
    return True

arr = [121, 131, 202]
print(check_palindrome(arr))