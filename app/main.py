import sys

from app import scan

def evaluate(token):
    print(token.split(" ")[1])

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
