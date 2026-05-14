class RessourcePrice:
    def __init__(self, txt_price: str):
        self.dict_pricelist = {}
        txt_prices = txt_price.split(",")
        for pri in txt_prices:
            pri = pri.split(":")
            if pri.__len__() < 2:
                continue
            res_type = pri[0]
            value = int(pri[1])
            self.dict_pricelist[res_type] = value
    
    def __copy__(self):
        new_rp = RessourcePrice("")
        new_rp.dict_pricelist = self.dict_pricelist.copy()
        return new_rp

    def __add__(self, other):
        new_ressourde = self.__copy__()
        for k in self.dict_pricelist:
            if k in other.dict_pricelist.keys():
                new_ressourde.dict_pricelist[k] += other.dict_pricelist[k]
        for k in other.dict_pricelist:
            if k not in self.dict_pricelist.keys():
                new_ressourde.dict_pricelist[k] = other.dict_pricelist[k]
        return new_ressourde

    def __sub__(self, other):
        new_ressourde = self.__copy__()
        for k in self.dict_pricelist:
            if k in other.dict_pricelist.keys():
                new_ressourde.dict_pricelist[k] -= other.dict_pricelist[k]
        for k in other.dict_pricelist:
            if k not in self.dict_pricelist.keys():
                new_ressourde.dict_pricelist[k] = -other.dict_pricelist[k]
        return new_ressourde

    def __mul__(self, other):
        if type(other) == RessourcePrice:
            new_ressourde = self.__copy__()
            for k in self.dict_pricelist:
                if k in other.dict_pricelist.keys():
                    new_ressourde.dict_pricelist[k] *= other.dict_pricelist[k]
                else:
                    new_ressourde.dict_pricelist.pop(k)
            return new_ressourde

        if type(other) in [int, float]:
            new_ressourde = self.__copy__()
            for k in self.dict_pricelist:
                new_ressourde.dict_pricelist[k] *= other
                new_ressourde.dict_pricelist[k] = int(new_ressourde.dict_pricelist[k])
            return new_ressourde

    def __repr__(self):
        str = ""
        count = 0
        for k in self.dict_pricelist:
            if count != 0:
                str += ","
            v = self.dict_pricelist[k]
            str += f"{k}:{v}"
            count += 1
        return str