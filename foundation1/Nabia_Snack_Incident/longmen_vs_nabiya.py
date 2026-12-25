
import random

NAGATO_name = "长门"
NABIYA_name = "纳比亚"

NAGATO_MAX_HP = 115
NABIYA_MAX_HP = 105

NAGATO_HP = NAGATO_MAX_HP
NABIYA_HP = NABIYA_MAX_HP

CRITICAL_HIT_THRESHOLD = 15


def display_status(name, current_HP, MAX_HP):
    print(f"[{name}]HP: {current_HP} / {MAX_HP}")


def roll_dice(num):
    if num < 0:
        raise ValueError("骰子数量不能为负数")

    total = 0
    while num > 0:
        point = random.randint(1, 6)
        total += point
        num -= 1

    return total


def choose_nagato_action(NAGATO_HP, NABIYA_HP):
    if NAGATO_HP < 30:
        return "defend"
    elif NABIYA_HP < 20:
        return "special"
    else:
        return "attack"


def calculate_attack_damage(dice=3):
    return roll_dice(dice)


def calculate_defense_value(dice=2):
    return roll_dice(dice)


def check_critical_hit(dice_result):
    return dice_result >= CRITICAL_HIT_THRESHOLD


def nabiya_ai_action(NABIYA_HP):
    if NABIYA_HP <= 40:
        return "defend"
    else:
        return "attack"


def calculate_final_damage(attack_value, defense_value):
    if attack_value < 0 or defense_value < 0:
        raise ValueError("数值不能为负")

    final = attack_value - defense_value
    return max(0, final)


def apply_damage(current_HP, damage, defense=0):
    final_damage = calculate_final_damage(damage, defense)
    return max(0, current_HP - final_damage)


def is_battle_over(NAGATO_HP, NABIYA_HP):
    return NAGATO_HP <= 0 or NABIYA_HP <= 0


def get_battle_result(NAGATO_HP, NABIYA_HP):
    if NAGATO_HP <= 0 and NABIYA_HP <= 0:
        return "draw"
    elif NABIYA_HP <= 0:
        return "nagato"
    elif NAGATO_HP <= 0:
        return "nabiya"
    else:
        return "draw"


def main_battle_loop(max_turns=100):
    global NAGATO_HP, NABIYA_HP

    NAGATO_HP = NAGATO_MAX_HP
    NABIYA_HP = NABIYA_MAX_HP

    for turn_count in range(1, max_turns + 1):
        damage1 = 0
        damage2 = 0
        defense_value1 = 0
        defense_value2 = 0

        print(f"第 {turn_count} 回合")
        print("==新回合开始！==")
        display_status(NABIYA_name, NABIYA_HP, NABIYA_MAX_HP)
        display_status(NAGATO_name, NAGATO_HP, NAGATO_MAX_HP)

        print("长门行动")
        action = choose_nagato_action(NAGATO_HP, NABIYA_HP)

        if action == "attack":
            damage1 = calculate_attack_damage()
            if check_critical_hit(damage1):
                damage1 *= 2
                print("BIG SEVEN! :-)")
            print(f"长门造成 {damage1} 点攻击伤害")

        elif action == "defend":
            defense_value1 = calculate_defense_value()
            print(f"长门获得 {defense_value1} 点防御")

        else:
            point = random.randint(1, 100)
            if point <= 45:
                damage1 = 24
                print(f"长门特殊技能判定成功，造成 {damage1} 点伤害")
            else:
                print("长门特殊技能判定失败，造成 0 点伤害")

        print("纳比亚行动")
        action = nabiya_ai_action(NABIYA_HP)

        if action == "attack":
            damage2 = calculate_attack_damage()
            print(f"纳比亚造成 {damage2} 点攻击伤害")
        else:
            defense_value2 = calculate_defense_value()
            print(f"纳比亚获得 {defense_value2} 点防御")

        NABIYA_HP = apply_damage(NABIYA_HP, damage1, defense_value2)
        NAGATO_HP = apply_damage(NAGATO_HP, damage2, defense_value1)

        print("==本回合结算==")
        display_status(NAGATO_name, NAGATO_HP, NAGATO_MAX_HP)
        display_status(NABIYA_name, NABIYA_HP, NABIYA_MAX_HP)

        result = get_battle_result(NAGATO_HP, NABIYA_HP)
        if result != "draw":
            print("==战斗结束==")
            return result

    print("==战斗结束：达到最大回合数==")
    return "draw"


if __name__ == "__main__":
    main_battle_loop()
