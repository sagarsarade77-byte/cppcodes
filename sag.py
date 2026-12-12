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