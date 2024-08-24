import sys

class Scanner:
    EXIT_CODE_OK = 0
    EXIT_CODE_ERROR = 65

    RESERVED_WORDS = {
        "and" : "AND",
        "class" : "CLASS",
        "else" : "ELSE",
        "false" : "FALSE",
        "for" : "FOR",
        "fun" : "FUN",
        "if" : "IF",
        "nil" : "NIL",
        "or" : "OR", 
        "print" : "PRINT",
        "return" : "RETURN",
        "super" : "SUPER",
        "this" : "THIS",
        "true" : "TRUE",
        "var" : "VAR", 
        "while" : "WHILE"
    }

    def __init__(self, fileContents):
        self.fileContents = fileContents
        self.currentIndex = 0
        self.currentLine = 1

    def scanContents(self):
        exitCode = self.EXIT_CODE_OK

        if self.fileContents:
            while self.currentIndex < len(self.fileContents):
                c = self.fileContents[self.currentIndex];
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
                elif c.isalpha() or c == '_':
                    word = self.processWord()
                    if word in Scanner.RESERVED_WORDS:
                        print(f"{Scanner.RESERVED_WORDS[word]} {word} null")
                    else:
                        print(f"IDENTIFIER {word} null")
                elif c.isdigit():
                    number = self.processNumber()
                    numberFormatted = "{:.1f}".format(float(number)) if float(number) == int(float(number)) else number
                    print(f'NUMBER {number} {numberFormatted}')
                elif c == '"':
                    str, isErrorDetected = self.processString()
                    if isErrorDetected:
                        print(f"[line {self.currentLine}] Error: Unterminated string.", file=sys.stderr)
                        exitCode = Scanner.EXIT_CODE_ERROR
                    else:
                        print(f'STRING "{str}" {str}')
                elif c == '/':
                    isMatching = self.isNextIndexStartingComment()
                    print("SLASH / null") if not isMatching else None
                elif c == '!':
                    isMatching = self.isNextIndexMatching('=')
                    print("BANG_EQUAL != null" if isMatching else "BANG ! null")
                elif c == '=':
                    isMatching = self.isNextIndexMatching('=')
                    print("EQUAL_EQUAL == null" if isMatching else "EQUAL = null")
                elif c == '<':
                    isMatching = self.isNextIndexMatching('=')
                    print("LESS_EQUAL <= null" if isMatching else "LESS < null")
                elif c == '>':
                    isMatching = self.isNextIndexMatching('=')
                    print("GREATER_EQUAL >= null" if isMatching else "GREATER > null")
                elif c == ' ' or c == '\t' or c == '\r':
                    pass
                elif c == '\n':
                    self.currentLine += 1
                else:
                    print(f"[line {self.currentLine}] Error: Unexpected character: {c}", file=sys.stderr)
                    exitCode = Scanner.EXIT_CODE_ERROR
                self.currentIndex += 1
        return exitCode        

    def processWord(self):
        result = ""
        isWordReady = False

        while not isWordReady:
            c = self.fileContents[self.currentIndex]
            if not c.isspace() and c not in "()[]{}.,":
                result += c
            else:
                isWordReady = True
                self.currentIndex -= 1
            
            if not isWordReady:
                if self.currentIndex == len(self.fileContents) - 1:
                    isWordReady = True
                else:
                    self.currentIndex += 1
        
        return result
    
    def processNumber(self):
        result = ""
        isNumberReady = False
        isFloat = False
        while not isNumberReady:
            c = self.fileContents[self.currentIndex]
            if c.isdigit():
                result += c
            elif c == "." and not isFloat:
                result += c
                isFloat = True
            else:
                isNumberReady = True
                self.currentIndex -= 1

            if not isNumberReady:
                if self.currentIndex == len(self.fileContents) - 1:
                    isNumberReady = True
                else:
                    self.currentIndex += 1


        if isFloat and result[len(result) - 1] == ".":
            result = result[0:len(result) - 1]
            self.currentIndex -= 1

        return result


    def processString(self):
        str = ""
        self.currentIndex += 1
        isStringReady = False
        isErrorDetected = False
        while not isStringReady:
            c = self.fileContents[self.currentIndex]
            if not c == '"':
                str += c
            else:
                isStringReady = True
                self.currentIndex -= 1 

            if self.currentIndex == len(self.fileContents) - 1:
                if not isStringReady:
                    isStringReady = True
                    isErrorDetected = True
            else:
                self.currentIndex += 1


        return str, isErrorDetected

    def isNextIndexMatching(self, char):
        isMatching = self.currentIndex < (len(self.fileContents) - 1) and self.fileContents[self.currentIndex + 1] == char;
        if isMatching:
            self.currentIndex += 1

        return isMatching

    def isNextIndexStartingComment(self):
        isComment = self.isNextIndexMatching('/')

        if not isComment:
            return False
    
        commentEnded = False;
        while not commentEnded:
            self.currentIndex += 1
            nextCharacter = self.fileContents[self.currentIndex]
            if nextCharacter == '\n':
                commentEnded = True
                self.currentLine += 1
            if self.currentIndex == (len(self.fileContents) - 1):
                commentEnded = True
    
        return True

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
    
    scanner = Scanner(fileContents)
    exitCode = scanner.scanContents()

    print("EOF  null") # Placeholder, remove this line when implementing the scanner
    sys.exit(exitCode)

if __name__ == "__main__":
    main()
