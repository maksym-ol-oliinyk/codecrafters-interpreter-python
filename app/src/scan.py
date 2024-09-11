import sys
from app.src.util import util

class Scanner:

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
        self.tokens = []
        self.exitCode = util.ErrorCodeUtil.EXIT_CODE_OK

    def scanContents(self):
        exitCode = util.ErrorCodeUtil.EXIT_CODE_OK
        result = []

        if self.fileContents:
            while self.currentIndex < len(self.fileContents):
                c = self.fileContents[self.currentIndex];
                if c == '(':
                    result.append("LEFT_PAREN ( null")
                elif c == ')':
                    result.append("RIGHT_PAREN ) null")
                elif c == '{':
                    result.append("LEFT_BRACE { null")
                elif c == '}':
                    result.append("RIGHT_BRACE } null")
                elif c == ',':
                    result.append("COMMA , null")
                elif c == '.':
                    result.append("DOT . null")
                elif c == '-':
                    result.append("MINUS - null")
                elif c == '+':
                    result.append("PLUS + null")
                elif c == ';':
                    result.append("SEMICOLON ; null")
                elif c == '*':
                    result.append("STAR * null")
                elif c.isalpha() or c == '_':
                    word = self.processWord()
                    if word in Scanner.RESERVED_WORDS:
                        result.append(f"{Scanner.RESERVED_WORDS[word]} {word} null")
                    else:
                        result.append(f"IDENTIFIER {word} null")
                elif c.isdigit():
                    number = self.processNumber()
                    numberFormatted = self.formatNumber(number)
                    result.append(f'NUMBER {number} {numberFormatted}')
                elif c == '"':
                    str, isErrorDetected = self.processString()
                    if isErrorDetected:
                        print(f"[line {self.currentLine}] Error: Unterminated string.", file=sys.stderr)
                        exitCode = util.ErrorCodeUtil.EXIT_CODE_ERROR
                    else:
                        result.append(f'STRING "{str}" {str}')
                elif c == '/':
                    isMatching = self.isNextIndexStartingComment()
                    result.append("SLASH / null") if not isMatching else None
                elif c == '!':
                    isMatching = self.isNextIndexMatching('=')
                    result.append("BANG_EQUAL != null" if isMatching else "BANG ! null")
                elif c == '=':
                    isMatching = self.isNextIndexMatching('=')
                    result.append("EQUAL_EQUAL == null" if isMatching else "EQUAL = null")
                elif c == '<':
                    isMatching = self.isNextIndexMatching('=')
                    result.append("LESS_EQUAL <= null" if isMatching else "LESS < null")
                elif c == '>':
                    isMatching = self.isNextIndexMatching('=')
                    result.append("GREATER_EQUAL >= null" if isMatching else "GREATER > null")
                elif c == ' ' or c == '\t' or c == '\r':
                    pass
                elif c == '\n':
                    self.currentLine += 1
                else:
                    print(f"[line {self.currentLine}] Error: Unexpected character: {c}", file=sys.stderr)
                    exitCode = util.ErrorCodeUtil.EXIT_CODE_ERROR
                self.currentIndex += 1

        
        self.tokens = result
        self.exitCode = exitCode    

    def formatNumber(self, number):
        result = number

        if float(number) == int(float(number)):
            result = "{:.1f}".format(float(number)) 
        else:
            result = str(float(number)).rstrip('0').rstrip('.')

        return result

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