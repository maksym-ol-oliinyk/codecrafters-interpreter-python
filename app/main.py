import sys

from app import scan

def evaluate(token):
    #TODO refactor and understand why int formatting does not work
    arr = token.split(" ")
    tokenType = arr[0]

    if(tokenType == 'NUMBER'):
        print(arr[1])
    elif(tokenType == 'STRING'):
        #TODO optimize it
        if len(arr) == 3:
            print(arr[2])
        if len(arr) == 5:
            print(arr[3], end=" ")
            print(arr[4])
        if len(arr) == 7:
            print(arr[4], end=" ")
            print(arr[5], end=" ")
            print(arr[6])
    elif(tokenType == 'LEFT_PAREN' or tokenType == 'RIGHT_PAREN'):
        pass
    else:
        print(arr[1])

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
        for token in scanner.tokens:
            evaluate(token)
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

if __name__ == "__main__":
    main()
