# Question 16(a)
# Examination Number: 

# Prompt the user to enter a password and store the value entered in the variable password
password = input("Enter a password: ")
print(f"Password: {password}")

LOWER_CASE_LETTERS = "abcdefghijklmnopqrstuvwxyz"
UPPER_CASE_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIGITS = "0123456789"

# The variables lowercase and uppercase indicate the presence or absence of lowercase and uppercase characters in the password
lowercase = False  # True if password contains a lowercase letter
uppercase = False  # True if password contains an uppercase letter
has_digit = False
start_digit = False
end_digit = False

score = 0

# Loop through each character in the password and check the password for specific characters
for position, character in enumerate(password):
    
    if character in LOWER_CASE_LETTERS:
        lowercase = True
    if character in UPPER_CASE_LETTERS:
        uppercase = True
    if character in DIGITS:
        has_digit = True
    
    # Complex rulesets
    
    if character in DIGITS and position == 0:
        start_digit = True
        
    if character in DIGITS and position == (len(password) - 1):
        end_digit = True

# Calculate the score based on the rules
# Initalise score

# Rule 1
if len(password) > 7:
    score += 5
elif len(password) >= 4 and len(password) < 7:
    score += 2
else:
    score -= 2

# Rule 2
if lowercase:
    score += 1
    
if uppercase:
    score += 2

# Rule 3
if lowercase and uppercase:
    score += 5
    
if has_digit:
    score += 5
    
if start_digit:
    score += 1
    
if end_digit:
    score += 1
    
if start_digit and end_digit:
    score += 2
    
if has_digit and lowercase != True and uppercase != True:
    score = -1 
    


# Display the score
print(f"Score: {score}")

