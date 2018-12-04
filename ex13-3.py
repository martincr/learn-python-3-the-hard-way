from sys import argv
# read the WYSS section for how to run this

script, filling, dressing = argv
print("The script is called: ", script)

print(f"Your favorite filling is a {filling}")
print(f"Your favorite dressing is {dressing}.")

print("What's the second variable name? ")
side = input()
print(f"And you like {side} as your side.")