stored_password = '321ssap'
typed_password =input('enter your typed_password ')
def login(stored_password,user_input):
    reversed_input = user_input[::-1]
    if reversed_input ==stored_password:
        return 'login successfull'
    else:
        return 'login failed'
   
print(login(stored_password,typed_password))