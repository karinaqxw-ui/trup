import colorama

print(dir(colorama))
from colorama import init, Fore, Back, Style

init()

print(Fore.GREEN + "Зелений текст")
print(Back.RED + "Червоний фон")
print(Style.BRIGHT + "Яскраво")
print(Style.RESET_ALL + "Звичайний текст")
