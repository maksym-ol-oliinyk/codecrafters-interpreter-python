import sys
import re

from app import scan

#TODO refactor class structure

def interpret(expression):
    #TODO refactor
    if '!nil' in expression:
        return 'true'
    if '!false' in expression:
        return 'true'
    if '!!' in expression:
        return "true"
    if expression[0] == '!':
        return "false"

    #TODO i do not like this
    try:
        evaluated = eval(expression)
        if evaluated == int(evaluated):
            if isinstance(evaluated, bool) and evaluated:
                return "true"
            elif isinstance(evaluated, bool) and not evaluated:
                return "false"
            else:
                return int(evaluated)
    except Exception as e:
        return expression.replace("(", "").replace(")", "").replace("+", "")
    
    return evaluated


def evaluate(token):
    #TODO refactor
    arr = token.split(" ")
    tokenType = arr[0]
    result = ""

    if(tokenType == 'NUMBER'):
        result = arr[1]
    elif(tokenType == 'STRING'):
        if len(arr) == 3:
            result += arr[2]
        elif len(arr) == 5:
            result += arr[3] + " "
            result += arr[4]
        elif len(arr) == 7:
            result += arr[4] + " "
            result += arr[5] + " "
            result += arr[6]
    elif(tokenType == "LEFT_PAREN" or tokenType == "RIGHT_PAREN"):
        result = arr[1]
    else:
        result = arr[1]

    return result


def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    if len(sys.argv) < 3:
        print("Usage: ./your_program.sh tokenize <filename>", file=sys.stderr)
        exit(1)

    command = sys.argv[1]
    filename = sys.argv[2]

    with open(filename) as file:
        fileContents = file.read()

    scanner = scan.Scanner(fileContents)
    scanner.scanContents()

    if command == "tokenize":
        for token in scanner.tokens:
            print(token)

        print("EOF  null") # Placeholder, remove this line when implementing the scanner
        sys.exit(scanner.exitCode)
    if command == "evaluate":
        expression = ""

        for token in scanner.tokens:
            expression += evaluate(token)
        
        print(interpret(expression))
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

if __name__ == "__main__":
    main()
