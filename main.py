from pyscript import display
from js import document

def register(e):

    document.getElementById('output').innerHTML = ''
    password = document.getElementById('password').value
    username = document.getElementById('username').value
    password_length = len(password)
    username_length = len(username)

    if len(password) >= 10: 
        if len(username) >= 7:
            if (not password.isalpha()) and (not password.isdigit()):
                display(f'Account created successfully!', target='output')
            else:
                display(f'Invalid input! Password must contain both letters and numbers.', target='output')
        else:
            display(f'Invalid input! Username must be {7 - len(username)} to proceed', target = 'output')
    else:
        display(f'Invalid input! Password must be {10 - len(password)} to proceed', target = 'output')

    
