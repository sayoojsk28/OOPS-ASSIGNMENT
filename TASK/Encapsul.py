class Addition:
    def __init__(self,num):
        
        self.__num=num

    def addi(self,nu):
        self.__num+=nu
    
    def disp(self):
        return self.__num
    
add=Addition(20)
add.addi(40)
print("The sum is:",add.disp())