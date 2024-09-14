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

        print("EOF  null") #TODO refactor add it to scanner
        sys.exit(scanner.exitCode)
    if command == "evaluate":
        expression = ""
        for token in scanner.tokens:
            expression += interpreter.evaluate(token)  #TODO think about renaming
        interpreted = interpreter.interpret(expression)

        print(interpreted) if not interpreted == None else None
        sys.exit(interpreter.exitCode)
    if command == "parse":
        for token in scanner.tokens:

            #TODO stopped here, refactor
            print(token.split(" ")[2] if token.split(" ")[2] != "null" else token.split(" ")[1])
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        exit(1)

if __name__ == "__main__":
    main()
