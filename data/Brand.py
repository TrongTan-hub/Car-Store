class Brand :
    def __init__(self,bID,bName,bSound,price):
        self.bID =bID
        self.bName = bName
        self.bSound = bSound
        self.price = price
#getter
    def get_bID(self):
        return self.bID

    def get_bName(self):
        return self.bName

    def get_bSound(self):
        return self.bSound

    def get_price(self):
        return self.price
    #setter
    def set_bID(self, bID):
        self.bID = bID

    def set_bName(self, bName):
        self.bName = bName

    def set_bSound(self, bSound):
        self.bSound = bSound

    def set_price(self, price):
        self.price = price

    def __str__(self):
        return f'{self.bID} | {self.bName} | {self.bSound} | {self.price:.2f}'