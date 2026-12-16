from dataclasses import dataclass, field
from typing import Self

@dataclass
class CoffeeOrder:
    base: str = "Americano"
    size: str = "medium"
    ice: str = "normal"
    toppings: list[str] = field(default_factory=list)

    def summary(self) -> str:
        extras = f" ＋ 加料：{', '.join(self.toppings)}" if self.toppings else ""
        return f"{self.size} {self.base}（{self.ice}）{extras}"

class CoffeeOrderBuilder:
    def __init__(self):
        self._order = CoffeeOrder()

    def set_base(self, base: str) -> Self:
        self._order.base = base
        return self

    def set_size(self, size: str) -> Self:
        self._order.size = size
        return self

    def set_ice(self, ice: str) -> Self:
        self._order.ice = ice
        return self

    def add_topping(self, topping: str) -> Self:
        self._order.toppings.append(topping)
        return self

    def build(self) -> CoffeeOrder:
        result = self._order
        self._order = CoffeeOrder()
        return result

if __name__ == "__main__":
    custom_drink = (
        CoffeeOrderBuilder()
        .set_base("拿鐵")
        .set_size("大杯")
        .set_ice("去冰")
        .add_topping("燕麥奶")
        .build()
    )
    print(custom_drink.summary())