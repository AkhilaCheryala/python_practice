def is_palindrome(message):
    cleaned =message.replace(' ','').lower()
    reversed_mes = cleaned[::-1]
    if cleaned == reversed_mes:
        return 'yes'
    else:
        return'no'
print(is_palindrome('race car'))
