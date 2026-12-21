from __future__ import annotations
import skills
from skills import Skill
from effects import Effect
import random

class Pokemon:
    name: str
    type: str

    def __init__(self, hp: int, attack: int, defense: int, dodge_rate: float) -> None:
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.defense = defense
        self.skills = self.initialize_skills()
        self.alive = True
        self.effects = []
        self.dodge_rate = dodge_rate
        self.is_shielded = False
        self.shield_multiplier = 1.0
        self.charging_skill = None
        self.charge_turns = 0
        self.is_ready_to_fire = False
        self.is_frozen_turn = False

    def attack(self, target: Pokemon, skill: Skill) -> None:
        damage = skill.damage
        effectiveness = self.type_effectiveness(target)
        damage = int(damage * effectiveness)
        if effectiveness > 1.0:
            print("非常有效！")
        elif effectiveness <= 1.0:
            print("不是很奏效")
        if damage > 0:
            target.receive_damage(damage)

    def initialize_skills(self) -> list:
        raise NotImplementedError

    def use_skill(self, skill: Skill, opponent: Pokemon):
        print(f"{self.name} 使用 {skill.name}")
        skill.execute(self, opponent)

    def heal_self(self, amount: int) -> None:
        if not isinstance(amount, int):
            amount = int(amount)

        self.hp = min(self.max_hp, self.hp + amount)
        print(f"{self.name} 恢复 {amount}点 HP! 目前HP: {self.hp}/{self.max_hp}")

    def receive_damage(self, damage: int, attacker: Pokemon = None) -> None:
        if random.random() < self.dodge_rate:
            print(f"{self.name} 闪避这次攻击!")
            if attacker:
                self.on_dodge(attacker)
            return
        if not isinstance(damage, int):
            damage = int(damage)
        damage = self.on_take_damage(damage)
        damage -= self.defense
        if damage <= 0:
            print(f"{self.name}的防御吸收了这次攻击!")
            return

        self.hp -= damage
        print(
            f"{self.name} 受到 {damage} 点伤害! Remaining HP: {max(0, self.hp)}/{self.max_hp}")
        if self.hp <= 0:
            self.hp = 0
        if self.hp <= 0:
            self.alive = False
            print(f"{self.name}已经被击倒!")

    def add_status_effect(self, effect: Effect) -> None:
        for current in self.effects:
            if type(current) == type(effect):
                current.duration = max(current.duration, effect.duration)
                return
        self.effects.append(effect)

    def apply_effects(self) -> None:
        for effect in self.effects[:]:
            effect.apply(self)

    def remove_effect(self, effect: Effect) -> None:
        if effect in self.effects:
            self.effects.remove(effect)

    def type_effectiveness(self, opponent: Pokemon) -> float:
        raise NotImplementedError

    def begin(self) -> None:
        if self.charging_skill:
            self.charge_turns += 1
            print(f"{self.name} 正在为 {self.charging_skill.name} 蓄力... ({self.charge_turns}/{self.charging_skill.charge_time})")

    def __str__(self) -> str:
        return f"{self.name} type: {self.type}"

    def on_take_damage(self, damage: int) -> int:
        if self.is_shielded:
            reduced_damage = int(damage * self.shield_multiplier)
            print(f"{self.name} 的护盾生效！伤害减少为 {reduced_damage}")
            self.is_shielded = False
            return reduced_damage
        return damage

    def on_dodge(self, attacker: Pokemon) -> None:
        pass


class GlassPokemon(Pokemon):
    type = "草"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        effectiveness = 1.0
        opponent_type = opponent.type

        if opponent_type == "水":
            effectiveness = 2.0
        elif opponent_type == "火":
            effectiveness = 0.5
        return effectiveness

    def begin(self) -> None:
        super().begin()
        self.glass_attribute()

    def glass_attribute(self) -> None:
        amount = int(self.max_hp * 0.1)
        self.hp = min(self.max_hp, self.hp + amount)
        print(
            f"{self.name} 恢复 {amount} HP在这个回合。 目前 HP: {self.hp}/{self.max_hp}"
        )


class Bulbasaur(GlassPokemon):
    name = "妙蛙种子"

    def __init__(self, hp=100, attack=50, defense=10,) -> None:
        super().__init__(hp, attack, defense, dodge_rate=0.1)

    def initialize_skills(self) -> list:
        return [skills.SeedBomb(damage=50), skills.ParasiticSeeds(amount=10)]


class Electricity(Pokemon):
    type = "电"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        effectiveness = 1.0
        opponent_type = opponent.type
        if opponent_type == "水":
            effectiveness = 2.0
        elif opponent_type == "草":
            effectiveness = 0.5
        return effectiveness


    def on_dodge(self, attacker: Pokemon) -> None:
        if not self.skills or not attacker.alive:
            return
        skill = random.choice(self.skills)
        print(f"电击! {self.name} 闪避之后立刻使用 {skill.name} !")
        self.use_skill(skill, attacker)


class PikaChu(Electricity):
    name = "皮卡丘"

    def __init__(self, hp=80, attack=35, defense=5) -> None:
        super().__init__(hp, attack, defense, dodge_rate=0.3)

    def initialize_skills(self) -> list:
        return [skills.Thunderbolt(damage=49), skills.QuickAttack(damage=35)]


class Raichu(Electricity):
    name = "雷丘"

    def __init__(self, hp=60, attack=50, defense=5) -> None:
        super().__init__(hp, attack, defense, dodge_rate=0.6)

    def initialize_skills(self) -> list:
        return [skills.VoltTackle(damage=42), skills.ThunderWave()]


class WaterPokemen(Pokemon):
    type = "水"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        effectiveness = 1.0
        opponent_type = opponent.type
        if opponent_type == "火":
            effectiveness = 2.0
        elif opponent_type == "电":
            effectiveness = 0.5
        return effectiveness

    def on_take_damage(self, damage: int) -> int:
        damage = super().on_take_damage(damage)
        if random.random() < 0.3:
            reduced = int(damage * 0.5)
            print(f"{self.name} 被动生效！{damage} → {reduced}")
            return reduced
        return damage


class Squirtle(WaterPokemen):
    name = "杰尼龟"

    def __init__(self, hp=80, attack=25, defense=20):
        super().__init__(hp, attack, defense, dodge_rate=0.2)

    def initialize_skills(self) -> list:
        return [skills.AquaJet(damage=35), skills.Shield()]


class FirePokemon(Pokemon):
    type = "火"

    def type_effectiveness(self, opponent: Pokemon) -> float:
        effectiveness = 1.0
        opponent_type = opponent.type
        if opponent_type == "草":
            effectiveness = 2.0
        elif opponent_type == "水":
            effectiveness = 0.5
        return effectiveness

    def begin(self) -> None:
        super().begin()
        self.fire_attribute()

    def fire_attribute(self) -> None:
        boost = int(self.attack * 0.1)
        self.attack += boost
        print(f'{self.name}的攻击力提升了{boost}')

    def on_deal_take_damage(self):
        print(f"  {self.name} 造成伤害，攻击力提升至 {self.attack}！")


class Charmander(FirePokemon):
    name = "小火龙"

    def __init__(self, hp=80, attack=35, defense=10) -> None:
        super().__init__(hp, attack, defense, dodge_rate=0.1)

    def initialize_skills(self) -> list:
        return [skills.Ember(damage=49), skills.FlameCharge(damage=35)]