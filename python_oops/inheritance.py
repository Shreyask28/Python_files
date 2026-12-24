class car:
    color="black"

    @staticmethod
    def start():
        print("car started...")

    @staticmethod
    def stop():
        print("car stopped....")    


class toyotacar(car):
    def __init__(self, name):
        self.name=name

car1 =toyotacar("fortuner")
car2 =toyotacar("lc")

print(car1.name)

print(car1.start())





