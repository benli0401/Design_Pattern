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

def coffee_factory(coffee: str) -> Coffee:
    normalized = coffee.strip().lower()
    if normalized == "latte":
        return Latte()
    elif normalized == "americano":
        return Americano()
    raise ValueError(f"不支援的咖啡品項：{coffee}")

if __name__ == "__main__":
    print(coffee_factory(coffee="latte").build_coffee())