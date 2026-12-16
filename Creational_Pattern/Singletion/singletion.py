class DatabasePool:
    _instance: "DatabasePool | None" = None

    def __new__(cls) -> "DatabasePool":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection_count = 10
        return cls._instance


pool_a = DatabasePool()
pool_b = DatabasePool()
print(pool_a is pool_b)