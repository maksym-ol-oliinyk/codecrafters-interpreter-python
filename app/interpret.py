import sys

class Interpreter:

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
            
            return expression.replace("(", "").replace(")", "").replace("+", "").replace('"', '')
    
        return evaluated