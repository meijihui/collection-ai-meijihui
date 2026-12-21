from typing import TYPE_CHECKING
import random

if TYPE_CHECKING:
    from pokemon import Pokemon


class Effect:
    name: str

    def __init__(self, duration: int) -> None:
        self.duration = duration

    def apply(self, pokemon: "Pokemon") -> None:
        raise NotImplementedError

    def decrease_duration(self) -> None:
        self.duration -= 1
        print(f"{self.name} 效果的的持续时间减少，余剩回合: {self.duration}")


class PoisonEffect(Effect):
    name = "Poison"

    def __init__(self, damage: int = 10, duration: int = 3) -> None:
        super().__init__(duration)
        self.damage = damage

    def apply(self, pokemon: "Pokemon") -> None:
        pokemon.receive_damage(self.damage)
        print(f"{pokemon.name} 受到 {self.damage}点毒伤!")

class HealEffect(Effect):
    name = "Heal"

    def __init__(self, amount: int, duration: int = 3) -> None:
        super().__init__(duration)
        self.amount = amount
    def apply(self, pokemon: "Pokemon") -> None:
        pokemon.heal_self(self.amount)
        print(f"{pokemon.name} 恢复{self.amount}点生命!")

class FireEffect(Effect):
    name = "Fire"
    def __init__(self, damage: int = 10, duration: int = 3) -> None:
        super().__init__(duration)
        self.damage = damage
    def apply(self, pokemon: "Pokemon") -> None:
        pokemon.receive_damage(self.damage)
        print(f"{pokemon.name} 受到 {self.damage}点灼伤!")

class ParalysisEffect(Effect):
    name = "Paralysis"
    def __init__(self, duration: int = 3) -> None:
        super().__init__(duration)
    def apply(self, pokemon: "Pokemon") -> None:
        if random.randint(1,100)<=30 :
            print(f"麻痹奏效！对方本回合无法行动")
            pokemon.is_frozen_turn = True
        else:
            print(f"电流穿过，对方仍能行动")
            pokemon.is_frozen_turn = False

