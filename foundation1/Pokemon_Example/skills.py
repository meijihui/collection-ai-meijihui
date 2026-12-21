import random
from typing import TYPE_CHECKING
import effects

if TYPE_CHECKING:
    from pokemon import Pokemon


class Skill:
    name: str

    def __init__(self, charge_time: int = 0) -> None:
        self.charge_time = charge_time
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.name}"


class SeedBomb(Skill):
    name = "种子炸弹"

    def __init__(self, damage: int, activation_chance: int = 15) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance                

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
              
        opponent.receive_damage(self.damage)
        print(
            f"{user.name} 使用 {self.name}, 造成 {self.damage}点伤害给 {opponent.name}"
        )

        if random.randint(1, 100) <= self.activation_chance:
            opponent.add_status_effect(effects.PoisonEffect())
            print(f"{opponent.name} 被 {self.name}下毒了!")
        else:
            print(f"{self.name} 没有被{opponent.name}下毒成功.")


class ParasiticSeeds(Skill):
    name = "寄生种子"

    def __init__(self, amount: int) -> None:
        super().__init__()
        self.amount = amount

    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        user.add_status_effect(effects.HealEffect(self.amount))
        print(f"{user.name} 恢复 {self.amount}点 HP  {self.name}")
        opponent.add_status_effect(effects.PoisonEffect())
        print(f"{opponent.name} 被 {self.name}毒伤!")
class Thunderbolt(Skill):
    name = "十万伏特"
    def __init__(self,damage:int,activation_chance: int = 10) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        opponent.receive_damage(self.damage)
        print(f"{user.name}使用十万伏特 ，造成 {self.damage}伤害.")
        if random.randint(1, 100) <= self.activation_chance:
            opponent.add_status_effect(effects.ParalysisEffect())
            print(f'{opponent.name}被 {user.name}麻痹!')
        else:
            print('无效')
class  QuickAttack(Skill):
    name = "电光一闪"
    def __init__(self, damage: int, activation_chance: int = 10) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        opponent.receive_damage(self.damage)
        print(f'{user.name}使用电光一闪！造成{self.damage}点伤害')
        if random.randint(1, 100) <= self.activation_chance:
            opponent.receive_damage(self.damage)
            print(f'{user.name}判定成功！再次造成{self.damage}点伤害')
        else:
            print('判定失败')
class AquaJet(Skill):
    name = "水枪"
    def __init__(self, damage: int) -> None:
        super().__init__()
        self.damage = damage
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        opponent.receive_damage(self.damage)
        print(f'{user.name}使用水枪！造成{self.damage}点伤害！')
class Shield(Skill):
    name = "水盾"
    def __init__(self, reduction_rate: float = 0.5) -> None:
        super().__init__()
        self.reduction_rate = reduction_rate
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        user.is_shielded = True
        user.shield_multiplier = self.reduction_rate
        print(f"🛡️ {user.name} 举起了盾牌！接下来受到的伤害将降低 {(1 - self.reduction_rate) * 100:.0f}%！")
class Ember(Skill):
    name = "火花"
    def __init__(self, damage: int, activation_chance: int = 10) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        opponent.receive_damage(self.damage)
        print(f"{user.name}使用火花！对{opponent.name}造成{self.damage}伤害！")
        if random.randint(1, 100) <= self.activation_chance:
            opponent.add_status_effect(effects.FireEffect())
            print(f"{opponent.name}正在燃烧！")
class FlameCharge(Skill):
    name = "火焰吐息"
    def __init__(self, damage: int, activation_chance: int = 80) -> None:
        super().__init__(charge_time=1)
        self.damage = damage
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        if not user.is_ready_to_fire:
            print(f'{user.name}开始积蓄火焰能量！宝可梦有所警觉！')
            user.temp_dodge_boost=0.2
            user.is_ready_to_fire = True
            return "CHARGING"
        else:
            print(f"{user.name}释放了强大的蓄能爆炎！")
            final_damage=int (self.damage*3)
            opponent.receive_damage(final_damage)
            if random.randint(1, 100) <= self.activation_chance:
                opponent.add_status_effect(effects.FireEffect())
                print(f"{opponent.name}正在燃烧！")
            user.charging_skill=None
            user.charge_turns=0
            user.temp_dodge_boost=0
            user.is_ready_to_fire = False
            return "FINISHED"
class VoltTackle(Skill):
    name = "伏特攻击"
    def __init__(self, damage: int, activation_chance: int = 30) -> None:
        super().__init__()
        self.damage = damage
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        opponent.receive_damage(self.damage)
        if random.randint(1, 100) <= self.activation_chance:
            opponent.add_status_effect(effects.ParalysisEffect())
            print(f"{opponent.name}被麻痹！")
class ThunderWave(Skill):
    name = "电磁波"
    def __init__(self, activation_chance: int = 100) -> None:
        super().__init__()
        self.activation_chance = activation_chance
    def execute(self, user: "Pokemon", opponent: "Pokemon") -> None:
        if random.randint(1, 100) <= self.activation_chance:
            opponent.add_status_effect(effects.ParalysisEffect())
            print(f"{opponent.name}被麻痹！")



