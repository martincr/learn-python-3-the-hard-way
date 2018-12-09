from sys import argv

script, filename = argv

print(f"We're going to erase {filename}.")
print("If you don't want that, hit CTRL-C (^C).")
print("If you do want that, hit RETURN.")

input("?")

print("Opening the file...")
target = open(filename, 'w')

print("Truncating the file. Goodbye!")
target.truncate()

print("Now I'm going to ask you for three lines.")

line1 = input("line 1: ")
line2 = input("line 2: ")
line3 = input("line 3: ")

print("I'm going to write these to the file.")

# See https://gitlab.com/josharcher/LPTHW/blob/master/ex16/ex16.py
target.write('%s\n%s\n%s\n' % (line1, line2, line3))

# Print to the screen
print("And print these again.\n")

# Open
target = open(filename, 'r')

# Read
print(target.read())

print("And finally, we close it.")
target.close()