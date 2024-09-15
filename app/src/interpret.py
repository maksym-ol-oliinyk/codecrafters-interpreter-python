import sys
import re
from app.src.util import util

class Interpreter:

    def __init__(self):
        self.exitCode = util.ErrorCodeUtil.EXIT_CODE_OK

    def evaluate(self, token):
        arr = token.split(" ")
        tokenType = arr[0]
        result = ""

        if(tokenType == 'NUMBER'):
            result = arr[1]
        elif(tokenType == 'STRING'):
            arrayLen = len(arr)
            if arrayLen >= 3:
                maxElement = int((arrayLen - 1) / 2)
                for i in range(maxElement):
                    result += arr[i + 1] + " "
            if result.endswith(" "):
                result = result[:-1]
        elif(tokenType == "LEFT_PAREN" or tokenType == "RIGHT_PAREN"):
            result = arr[1]
        else:
            result = arr[1]

        return result
    
    def parse(self, token):
        arr = token.split(" ")
        tokenType = arr[0]
        result = ""

        if(tokenType == 'NUMBER'):
            result = arr[2]
        elif(tokenType == 'STRING'):
            arrayLen = len(arr)
            if arrayLen >= 3:
                maxElement = int((arrayLen - 1) / 2)
                for i in range(maxElement):
                    result += arr[i + 1] + " "
            if result.endswith(" "):
                result = result[:-1]
        elif(tokenType == "LEFT_PAREN" or tokenType == "RIGHT_PAREN"):
            result = arr[1]
        else:
            result = arr[1]

        result = result.replace('"', '')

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
            if not self.isValidMathOperation(expression) or not self.isValidCompare(expression) or expression[0] == "-":
                self.exitCode = util.ErrorCodeUtil.EXIT_CODE_RUNTIME_ERROR
                print("Operand must be a number.", file=sys.stderr)
                return None
            
            return expression.replace("+", "").replace('"', "").replace("(", "").replace(")", "")
        
        return evaluated
    
    def isValidCompare(self, expression):
        operands = re.split("[<>]", expression)
        if len(operands) > 1:
            return False
        
        return True

    def isValidMathOperation(self, expression):
        if not re.search("[+-/*]", expression):
            return True

        operands = re.split("[-/*]", expression)
        if len(operands) > 1:
            return False
        
        operandsPlus = re.split("[+]", expression)

        for operand in operandsPlus:
            if operand.isdigit() or operand == 'true' or operand == 'false' or operand == 'nil':
                return False
        
        return True
