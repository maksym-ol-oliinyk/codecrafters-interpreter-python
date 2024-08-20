import sys

EXIT_CODE_OK = 0
EXIT_CODE_ERROR = 65

def scanContents(fileContents):
    exitCode = EXIT_CODE_OK
    currentIndex = 0
    currentLine = 1

    if fileContents:
        while currentIndex < len(fileContents):
            c = fileContents[currentIndex];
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
            elif c == '"':
                str, currentIndex, isErrorDetected = processString(currentIndex, fileContents)
                if isErrorDetected:
                    print(f"[line {currentLine}] Error: Unterminated string.", file=sys.stderr)
                    exitCode = EXIT_CODE_ERROR
                else:
                    print(f'STRING "{str}" {str}')
            elif c == '/':
                isMatching, currentIndex, currentLine = isNextIndexStartingComment(currentIndex, currentLine, fileContents)
                print("SLASH / null") if not isMatching else None
            elif c == '!':
                isMatching, currentIndex = isNextIndexMatching('=', currentIndex, fileContents)
                print("BANG_EQUAL != null" if isMatching else "BANG ! null")
            elif c == '=':
                isMatching, currentIndex = isNextIndexMatching('=', currentIndex, fileContents)
                print("EQUAL_EQUAL == null" if isMatching else "EQUAL = null")
            elif c == '<':
                isMatching, currentIndex = isNextIndexMatching('=', currentIndex, fileContents)
                print("LESS_EQUAL <= null" if isMatching else "LESS < null")
            elif c == '>':
                isMatching, currentIndex = isNextIndexMatching('=', currentIndex, fileContents)
                print("GREATER_EQUAL >= null" if isMatching else "GREATER > null")
            elif c == ' ' or c == '\t' or c == '\r':
                pass
            elif c == '\n':
                currentLine += 1
            else:
                print(f"[line {currentLine}] Error: Unexpected character: {c}", file=sys.stderr)
                exitCode = EXIT_CODE_ERROR
            currentIndex += 1
    return exitCode

def processString(currentIndex, fileContents):
    c = ""
    str = ""
    currentIndex += 1
    isStringReady = False
    isErrorDetected = False
    while not isStringReady:
        c = fileContents[currentIndex]
        if not c == '"':
            str += c
        else:
            isStringReady = True
            currentIndex -= 1 #TODO: workaround, refactor all

        if currentIndex == len(fileContents) - 1:
            if not isStringReady:
                isStringReady = True
                isErrorDetected = True
        else:
            currentIndex += 1


    return str, currentIndex, isErrorDetected

def isNextIndexMatching(char, currentIndex, fileContents):
    isMatching = currentIndex < (len(fileContents) - 1) and fileContents[currentIndex + 1] == char;
    if isMatching:
        currentIndex += 1

    return isMatching, currentIndex

def isNextIndexStartingComment(currentIndex, currentLine, fileContents):
    isComment, currentIndex = isNextIndexMatching('/', currentIndex, fileContents)

    if not isComment:
        return False, currentIndex, currentLine
    
    commentEnded = False;
    while not commentEnded:
        currentIndex += 1
        nextCharacter = fileContents[currentIndex]
        if nextCharacter == '\n':
            commentEnded = True
            currentLine += 1
        if currentIndex == (len(fileContents) - 1):
            commentEnded = True
    
    return True, currentIndex, currentLine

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
        fileContents = file.read()
    
    exitCode = scanContents(fileContents)

    print("EOF  null") # Placeholder, remove this line when implementing the scanner
    sys.exit(exitCode)

if __name__ == "__main__":
    main()
