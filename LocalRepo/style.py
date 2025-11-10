import random
from colorama import Fore, Style, init

# Initialize colorama (for Windows too)
init(autoreset=True)

colors = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN, Fore.WHITE]

for i in range(20):  # 20 random color lines
    line = ""
    for j in range(50):  # 50 characters per line
        color = random.choice(colors)
        char = random.choice(['#', '*', '+', '@', '%', '$'])
        line += color + char
    print(line)
