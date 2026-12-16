from abc import ABC, abstractmethod


# --- 定義抽象介面（插座規格） ---
class Database(ABC):
    @abstractmethod
    def save(self, data: str) -> str:
        pass


class MySQLDatabase(Database):
    def save(self, data: str) -> str:
        return f"[MySQL 正式庫] 已寫入：{data}"


class MockDatabase(Database):
    def save(self, data: str) -> str:
        return f"[記憶體假庫] 模擬寫入：{data}"


# ❌ 沒有 DI：業務類別在內部自己寫死 MySQLDatabase()
class BadOrderService:
    def __init__(self) -> None:
        self.db = MySQLDatabase()  # 緊耦合！跑測試時會真的連去正式資料庫

    def create_order(self, item: str) -> str:
        return self.db.save(item)


# ✅ 有 DI（建構子注入）：只依賴抽象介面，由外部決定要塞哪個資料庫進來
class GoodOrderService:
    def __init__(self, db: Database) -> None:
        self.db = db  # 不管外面給真資料庫還是假資料庫，我都能運作

    def create_order(self, item: str) -> str:
        return self.db.save(item)


# 正式環境使用
prod_service = GoodOrderService(db=MySQLDatabase())
print(prod_service.create_order("拿鐵"))

# 單元測試環境使用（完全不需改動 GoodOrderService 任何一行程式碼）
test_service = GoodOrderService(db=MockDatabase())
print(test_service.create_order("測試拿鐵"))