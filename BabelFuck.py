import sys
import time

BFCHARS = {"0":"+", """1""":"-", "2":"<", "4":">",
           "3":"[", "5":"]", '6':".", "7":',', "o":""}

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <source_file>")
    sys.exit(1)

source_file = sys.argv[1]
print(f"Compiling: {source_file}")
file = open(source_file)
newlines = 0
for i, c in enumerate(file.read()):
    #time.sleep(0.1*i)
    print("Building AST...")
    if c == "\n":
        newlines+=1
SymbolTable = oct(newlines);
abcefghijk = ""
for c in SymbolTable:
    abcefghijk+=BFCHARS[c]

print(f"{f'{abcefghijk}'}")
    
