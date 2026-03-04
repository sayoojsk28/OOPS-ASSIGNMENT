class Father:
    def fat(self):
        print(" I am husband")

class Mother(Father):
    def mot(self):
        print("i am wife")

class son(Mother):
    def soni(self):
        print("I am son")

an=son()
an.fat()
an.mot()
an.soni()