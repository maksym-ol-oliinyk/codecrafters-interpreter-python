import sys
import re

#TODO error codes all in one file!!!!!
#!!!!!!!!!!!!!!!!!!!
#!!!!!!!!!!!!!!!!!!!!!
#!!!!!!!!!!!!!!!!!!

class Interpreter:
    EXIT_CODE_OK = 0
    EXIT_CODE_RUNTIME_ERROR = 70

    def __init__(self):
        self.exitCode = Interpreter.EXIT_CODE_OK

    def evaluate(self, token):
        arr = token.split(" ")
        tokenType = arr[0]
        result = ""

        if(tokenType == 'NUMBER'):
            result = arr[1]
        elif(tokenType == 'STRING'):

            #TODO refactor!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

            if len(arr) == 3:
                result += arr[1]
            elif len(arr) == 5:
                result += arr[1] + " "
                result += arr[2]
            elif len(arr) == 7:
                result += arr[1] + " "
                result += arr[2] + " "
                result += arr[3]
        elif(tokenType == "LEFT_PAREN" or tokenType == "RIGHT_PAREN"):
            result = arr[1]
        else:
            result = arr[1]

        return result

    def interpret(self, expression):
        if '!nil' in expression:
            return 'true'
        if '!false' in expression:
            return 'true'
        if '!!' in expression:
            return "true"
        if expression[0] == '!':
            return "false"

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
            
            #TODO refactor!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!
            #!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

            expression = expression.replace("(", "").replace(")", "").replace("+", "").replace('"', '')

            pattern = r'^[^\s/*\-+]+[\/*\-\+][^\s/*\-+]+$' #strings like "world*5"
            
            if re.fullmatch(pattern, expression) or expression[0] == "-":
                self.exitCode = Interpreter.EXIT_CODE_RUNTIME_ERROR
                print("Operand must be a number.", file=sys.stderr)
                return None
            
            return expression
        
        return evaluated