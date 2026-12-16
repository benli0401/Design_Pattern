from abc import ABC, abstractmethod

class System(ABC):
    @abstractmethod
    def build_System(self):
        pass

class Database(ABC):
    @abstractmethod
    def build_database(self):
        pass

class Windows(System):
    def __init__(self) -> None:
        self.system_name = "MicroSoft Windows"

    def build_System(self) -> str:
        return f"Build System: {self.system_name}"
    
class Mac(System):
    def __init__(self) -> None:
        self.system_name = "Apple Mac"

    def build_System(self) -> str:
        return f"Build System: {self.system_name}"

class MySQL(Database):
    def __init__(self) -> None:
        self.database_name = "MySQL"

    def build_database(self) -> str:
        return f"Build Database: {self.database_name}"

class PostgreSQL(Database):
    def __init__(self) -> None:
        self.database_name = "PostgreSQL"

    def build_database(self) -> str:
        return f"Build Database: {self.database_name}"

class SystemFactory(ABC):
    @abstractmethod
    def create_system(self) -> System:
        pass

    @abstractmethod
    def create_database(self) -> Database:
        pass

class WindowsFactory(SystemFactory):
    def create_system(self) -> System:
        return Windows()

    def create_database(self) -> Database:
        return MySQL()

class MacFactory(SystemFactory):
    def create_system(self) -> System:
        return Mac()

    def create_database(self):
        return PostgreSQL()

def setup_system(factory: SystemFactory) -> None:
    system = factory.create_system()
    database = factory.create_database()

    print(f"系統為: {system.build_System()}, 資料庫為: {database.build_database()}")


if __name__ == "__main__":
    setup_system(factory=WindowsFactory())
    setup_system(factory=MacFactory())