import autopep8

# Example code with formatting issues
code = """
def   add_numbers( a,b):
    return a+b

print(add_numbers( 5 ,10))
"""

# Format the code using Autopep8
formatted_code = autopep8.fix_code(code)

# Print the formatted code
print(formatted_code)

