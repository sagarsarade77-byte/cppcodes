my_str = 'hello world'

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)


my_str = 'hello world'

title_case_my_str = my_str.title()
print(title_case_my_str)


first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
print(full_name)

employee_info = full_name + ' is '
employee_card = f'Employee: {full_name}'

email = 'alice.johnson@example.com'
at_position = email.find('@')
print(f'Position of @: {at_position}')
username = email[:at_position]
print(f'Username: {username}')
has_at = '@' in email
print(f'Has @ symbol: {has_at}')

original_name = '  sARaH dAVis  '
print(f"Original name: '{original_name}'")

clean_email = original_name.strip().lower().replace(' ', '.') + '@company.com'
at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]
print(f'Email: {clean_email}')
print(f'Username: {email_user}')
display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

phone = '123-456-7890'
phone_clean = phone.replace('-', '')

ends_with_com = clean_email.endswith('.com')
print(ends_with_com)

my_var = 10
my_var += 5

print(my_var)

value = 12.5787

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value) 

total = 0.1 + 0.2

print(total)
print(f"{total:.2f}")

print(3 > 4) 


age = 12

if age>18:
    print("you are an adult ")
elif age<13:
    print("you are a teenager")
else:
    print("you are not an adult")



is_citizen = True
age = 25

if not is_citizen or age < 18:
    print('You are not eligible to vote')
else:
    print('You are eligible to vote')

name1 = "sagar"
age1 = 23

print(name1 or age1)

print(not 'hello') 

is_citizen = True
age = 25

if is_citizen and age >= 18:
    print('You are eligible to vote') # You are eligible to vote
else:
    print('You are not eligible to vote')



age = 19
is_student = True

if age < 18 or is_student:
    print('You are eligible for a student discount') # You are eligible for a student discount
else:
    print('You are not eligible for a student discount')





is_admin = True

if not is_admin:
    print('Access denied for non-administrators.') # Access denied for non-administrators.
else:
    print('Welcome, Administrator!')


response = None

if response is None:
    print('No answer yet')
else:
    print('An answer was given')

response = False

print(response is True) # False
print(response is False) # True
print(response is not None) # True


response = False

print(response is False)
print(response is not None)

is_member = True
discount = 0

if is_member:
    discount = 3
    print('User qualifies for membership discount')

show_time = 'Evening'
extra_charges = 0

if show_time == 'Evening':
    extra_charges = 2
    print('Extra charges will be applied')



tax_rate = 0.1

def calculate_tax(price):
    tax = price * tax_rate
    return tax

calculated_tax = calculate_tax(50)

print(calculated_tax)
print(tax_rate)


# new code

available_eggs = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()

def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        return available_eggs

    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use

use_eggs(available_eggs, 1)
print(available_eggs)

def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')

    return available_eggs

available_eggs = make_fried_egg(available_eggs)


check_kitchen_stock()



#new code

def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return 'The price should be a number'
    if not isinstance(discount, (int, float)):
        return 'The discount should be a number'

    if price <= 0:
        return 'The price should be greater than 0'

    if discount < 0 or discount >100:
        return 'The discount should be between 0 and 100'

    return price - (price * discount / 100)

print(apply_discount(100, 20))





#new code

def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value. '

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)

def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)


encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
decrypted_text = decrypt(encrypted_text, 13)
print(decrypted_text)



#new code


def create_character(character_name, strength, intelligence, charisma):
    if not isinstance(character_name, str):
        return 'The character name should be a string'
    if character_name == '':
        return 'The character should have a name'
    if len(character_name) > 10:
        return 'The character name is too long'
    if ' ' in character_name:
        return 'The character name should not contain spaces'

    stat_values = (strength, intelligence, charisma)
    if any(not isinstance(value, int) or isinstance(value, bool) for value in stat_values):
        return 'All stats should be integers'
    if any(value < 1 for value in stat_values):
        return 'All stats should be no less than 1'
    if any(value > 4 for value in stat_values):
        return 'All stats should be no more than 4'
    if sum(stat_values) != 7:
        return 'The character should start with 7 points'

    strength_dots = '●' * strength + '○' * (10 - strength)
    intelligence_dots = '●' * intelligence + '○' * (10 - intelligence)
    charisma_dots = '●' * charisma + '○' * (10 - charisma)

    return (
        f'{character_name}\n'
        f'STR {strength_dots}\n'
        f'INT {intelligence_dots}\n'
        f'CHA {charisma_dots}'
    )

print(create_character('ren', 4, 2, 1))
