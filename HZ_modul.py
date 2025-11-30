import time

def HZ_fuggveny(tipus):
    if tipus == "lágy tojás":
        return 8
    if tipus == "kemény tojás":
        return 12
    return None

class HZOsztaly:
    def __init__(self, percek):
        self.percek = percek

    def HZ_indit(self):
        mp = self.percek * 60
        while mp > 0:
            time.sleep(1)
            mp -= 1
        print("Letelt a főzési idő")