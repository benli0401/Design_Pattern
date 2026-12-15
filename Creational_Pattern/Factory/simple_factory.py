from abc import ABC, abstractmethod

class Coffee(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def build_coffee(self):
        pass


class Latte(Coffee):
    def __init__(self):
        pass

    def build_coffee(self):
        return "Building a Latte"


class Americano(Coffee):
    def __init__(self):
        pass

    def build_coffee(self):
        return "Building a Americano"

def coffee_factory(coffee: str):
    if coffee == "latte":
        return Latte()
    elif coffee == "americano":
        return Americano()
    else:
        return None

if __name__ == "__main__":
    print(coffee_factory(coffee="latte").build_coffee())