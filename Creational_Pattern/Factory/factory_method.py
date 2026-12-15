from abc import ABC, abstractmethod

# --- 產品層級 ---
class Coffee(ABC):
    @abstractmethod
    def brew(self) -> str:
        pass

class Latte(Coffee):
    def brew(self) -> str:
        return "沖煮一杯香濃拿鐵"

class Americano(Coffee):
    def brew(self) -> str:
        return "沖煮一杯經典美式"

# --- 工廠層級 ---
class CoffeeStore(ABC):
    def order_coffee(self) -> str:
        # 總部定義標準流程，但不知道具體會拿到哪種咖啡
        coffee = self.create_coffee()
        return f"完成訂單：{coffee.brew()}"

    @abstractmethod
    def create_coffee(self) -> Coffee:
        """工廠方法：交由子類別決定要實例化哪種咖啡"""
        pass

class LatteStore(CoffeeStore):
    def create_coffee(self) -> Coffee:
        return Latte()

class AmericanoStore(CoffeeStore):
    def create_coffee(self) -> Coffee:
        return Americano()

STORE_REGISTRY: dict[str, type[CoffeeStore]] = {
    "latte": LatteStore,
    "americano": AmericanoStore,
}

def handle_user_requests(choice: str):
    store_cls = STORE_REGISTRY.get(choice)
    if not store_cls:
        raise ValueError(f"不支援的品項: {choice}")

    store = store_cls().create_coffee()
    print(store.brew())

if __name__ == "__main__":
    handle_user_requests(choice="americano")