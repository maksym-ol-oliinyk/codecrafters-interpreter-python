import sys

from app.src import scan
from app.src import interpret

def main():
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

    interpreter = interpret.Interpreter()

    if command == "tokenize":
        for token in scanner.tokens:
            print(token)

        print("EOF  null") # Placeholder, remove this line when implementing the scanner
        sys.exit(scanner.exitCode)
    if command == "evaluate":
        expression = ""

        for token in scanner.tokens:
            expression += interpreter.evaluate(token)
        
        interpreted = interpreter.interpret(expression)

        print(interpreted) if not interpreted == None else None
        sys.exit(interpreter.exitCode)
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

if __name__ == "__main__":
    main()
