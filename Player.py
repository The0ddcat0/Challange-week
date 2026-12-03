class Player:
    def __init__(self, cash):
        self.cash = cash
        self.organs = {"a pint of blood":297.46,"a second pint of blood":297.46,"a third pint of blood":297.46,"a forth pint of blood":297.46,"a fifth pint of blood":297.46,"a sixth pint of blood":297.46,"a seventh pint of blood":297.46,"a eighth pint of blood":297.46,"a nineth pint of blood":297.46," your last pint of blood":297.46," your ligaments":4758.62,"your bones":4758.62,"64,516 dm of your skin":7932.33,"most of your skin":7932.33,"the last of your skin":7932.33,"your left cornea":19830.83,"your right cornea":19830.83,"your liver":56195.62,"your left kidney":138815.77,"your right kidney":138815.77,"your left lung":272343.33,"your right lung":272343.33,"your heart":562340.87}
        self.alive = True

    def organtrade(self):
        if self.cash < 0:
            print("uh oh you defaulted")    
        i = 0
        while i < len(self.organs) and self.cash < 0:
            if self.cash + list(self.organs.values())[i] >= 0:
                print(f"the loanshark took {list(self.organs.keys())[i]}")
                self.organs.pop(list(self.organs.keys())[i])
                self.cash = self.cash + list(self.organs.values())[i]
            i += 1