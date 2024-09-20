class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.currentPos = 0
    
    def pop(self):
        if self.currentPos >= len(self.tokens):
            return None
        result = self.tokens[self.currentPos]
        currentPos += 1

        return result
    
    def peek(self):
        if self.currentPos >= len(self.tokens):
            return None
        return self.tokens[self.currentPos]
    
    def parse(self):
        print(self.tokens)