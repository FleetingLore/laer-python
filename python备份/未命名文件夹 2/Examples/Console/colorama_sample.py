
from colorama import Fore, Back, Style, init

# Initialize Colorama (you need to call this first)
init()

# Print colored text
print(Fore.RED + 'This text is red.')
print(Fore.GREEN + 'This text is green.')
print(Fore.BLUE + 'This text is blue.')

# Reset the text color to the default
print(Style.RESET_ALL)

# Print colored background
print(Back.RED + 'This has a red background.')
print(Back.GREEN + 'This has a green background.')
print(Back.BLUE + 'This has a blue background.')

# Reset the background color to the default
print(Style.RESET_ALL)

# Combine text color and background color
print(Fore.YELLOW + Back.CYAN + 'This text has yellow foreground and cyan background.' + Style.RESET_ALL)
