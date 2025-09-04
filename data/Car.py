class Car:
    # format <ID, brand ID, color, frame ID, engine ID>
    def __init__(self,cID,bID,color,fID,eID):
        self.cID = cID
        self.bID = bID
        self.color = color
        self.fID = fID
        self.eID = eID
#setter
    def set_cID(self, cID):
        self.cID = cID

    def set_bID(self, bID):
        self.bID = bID

    def set_color(self, color):
        self.color = color

    def set_fID(self, fID):
        self.fID = fID

    def set_eID(self, eID):
        self.eID = eID

#getter
    def get_cID(self):
        return self.cID

    def get_bID(self):
        return self.bID

    def get_color(self):
        return self.color

    def get_fID(self):
        return self.fID

    def get_eID(self):
        return self.eID

#__str__
    def __str__(self):
        return f'{self.cID:10s}|{self.bID:10s}|{self.color:10s}|{self.fID:10s}|{self.eID:10s}'