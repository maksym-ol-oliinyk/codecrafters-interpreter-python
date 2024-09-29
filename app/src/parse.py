class Parser:
    def __init__(self, tokens):
        self.tokens = []
        for token in tokens:
            arr = token.split(" ")
            type = arr[0]
            if type != "RIGHT_PAREN":
                self.tokens.append(token)

        
        print(self.tokens)
        self.currentPos = 0
    
    def pop(self):
        if self.currentPos >= len(self.tokens):
            return None
        result = self.tokens[self.currentPos]
        self.currentPos += 1

        return result
    
    def peek(self):
        if self.currentPos >= len(self.tokens):
            return None
        return self.tokens[self.currentPos]

    def getValue(self, token):
        result = ""
        arr = token.split(" ")
        type = arr[0]
        if type == "LEFT_PAREN":
            result = "group"
        elif type == "RIGHT_PAREN":
            result =  ""
        elif type == "NUMBER":
            result = arr[2]
        elif type == 'STRING':
            arrayLen = len(arr)
            if arrayLen >= 3:
                maxElement = int((arrayLen - 1) / 2)
                for i in range(maxElement):
                    result += arr[i + 1] + " "
            if result.endswith(" "):
                result = result[:-1]
            result = result.replace('"', '')
        else:
            result = token.split(" ")[1]

        return result
    
    def parse(self):
        nextToken = self.pop()
        result = "§"
        while nextToken != None:
            tokenString = '(' + self.getValue(nextToken) + ' §)'
            if self.currentPos == len(self.tokens): 
                tokenString = self.getValue(nextToken)
            result = result.replace("§", tokenString)
            nextToken = self.pop()
        
        print(result)