def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:

        # Skip non-alphanumeric characters
        while left < right and not s[left].isalnum():
            left += 1

        while left < right and not s[right].isalnum():
            right -= 1

        # Compare characters
        if s[left].lower() != s[right].lower():
            return False

        # Move both pointers
        left += 1
        right -= 1

    return True
    


print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))
print(is_palindrome(" "))
