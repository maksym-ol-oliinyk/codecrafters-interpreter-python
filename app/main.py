import sys

EXIT_CODE_OK = 0
EXIT_CODE_ERROR = 65

def scanContents(file_contents):
    exitCode = EXIT_CODE_OK
    currentIndex = 0;

    if file_contents:
        while currentIndex < len(file_contents):
            c = file_contents[currentIndex];
            if c == '(':
                print("LEFT_PAREN ( null")
            elif c == ')':
                print("RIGHT_PAREN ) null")
            elif c == '{':
                print("LEFT_BRACE { null")
            elif c == '}':
                print("RIGHT_BRACE } null")
            elif c == ',':
                print("COMMA , null")
            elif c == '.':
                print("DOT . null")
            elif c == '-':
                print("MINUS - null")
            elif c == '+':
                print("PLUS + null")
            elif c == ';':
                print("SEMICOLON ; null")
            elif c == '*':
                print("STAR * null")
            elif c == '!':
                if currentIndex < (len(file_contents) - 1) and file_contents[currentIndex + 1] == '=':
                    print("BANG_EQUAL != null")
                    currentIndex += 1
                else:
                    print('BANG ! null')
            elif c == '=':
                if currentIndex < (len(file_contents) - 1) and file_contents[currentIndex + 1] == '=':
                    print("EQUAL_EQUAL == null")
                    currentIndex += 1
                else:
                    print('EQUAL = null')
            elif c == '<':
                if currentIndex < (len(file_contents) - 1) and file_contents[currentIndex + 1] == '=':
                    print("LESS_EQUAL <= null")
                    currentIndex += 1
                else:
                    print('LESS < null')
            elif c == '>':
                if currentIndex < (len(file_contents) - 1) and file_contents[currentIndex + 1] == '=':
                    print("GREATER_EQUAL >= null")
                    currentIndex += 1
                else:
                    print('GRATER > null')
            else:
                print(f"[line 1] Error: Unexpected character: {c}", file=sys.stderr)
                exitCode = EXIT_CODE_ERROR
            currentIndex += 1
    return exitCode

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    if len(sys.argv) < 3:
        print("Usage: ./your_program.sh tokenize <filename>", file=sys.stderr)
        exit(1)

    command = sys.argv[1]
    filename = sys.argv[2]

    if command != "tokenize":
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

    with open(filename) as file:
        file_contents = file.read()
    
    exitCode = scanContents(file_contents)

    print("EOF  null") # Placeholder, remove this line when implementing the scanner
    sys.exit(exitCode)

if __name__ == "__main__":
    main()
