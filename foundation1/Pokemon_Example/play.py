from __future__ import annotations
import copy
import random
import sys

import pokemon


def valid_choice(choice: str, range: int) -> bool:
    return choice.isdigit() and 1 <= int(choice) <= range


class Play:
    def __init__(self, all_pokemon) -> None:
        self.all_pokemon = all_pokemon
        self.player_team = []
        self.computer_team = []
        self.current_player_pokemon = None
        self.current_computer_pokemon = None
        self.turn = 0

    def player_choose_pokemon_team(self) -> None:
        print("=== 组建你的队伍 ===")
        print(f"目前共有 {len(self.all_pokemon)} 只宝可梦可供选择：")


        self.print_pokemon_list(self.all_pokemon)


        team_size = 3
        print(f"\n请连续选择 {team_size} 只宝可梦加入你的队伍：")

        while len(self.player_team) < team_size:
            try:
                choice = input(f"请输入第 {len(self.player_team) + 1} 只宝可梦的编号 (1-{len(self.all_pokemon)}): ")
                index = int(choice) - 1


                if 0 <= index < len(self.all_pokemon):
                    selected_pokemon = self.all_pokemon[index]


                    if selected_pokemon in self.player_team:
                        print(f"{selected_pokemon.name} 已经在你的队伍里了，请换一只！")
                    else:
                        self.player_team.append(selected_pokemon)
                        print(f"成功加入: {selected_pokemon.name}")
                else:
                    print("编号不存在，请输入正确的数字。")

            except ValueError:
                print("输入无效，请输入数字。")

        print("\n" + "=" * 30)
        print("队伍组建完成！你的队伍是：")
        for p in self.player_team:
            print(f"   - {p.name}")
        print("=" * 30 + "\n")

    def computer_choose_pokemon_team(self, pokemon_to_choose: list, num: int = 3) -> None:
        print(f"你的对手选择{num}宝可梦")
        selected_pokemons = random.sample(pokemon_to_choose, num)
        for selected in selected_pokemons:
            self.computer_team.append(copy.deepcopy(selected))
        print("💻  这些是你对手的队伍: ")
        self.print_pokemon_list(self.computer_team)

    def print_pokemon_list(self, pokemon_list: list) -> None:
        for i, p in enumerate(pokemon_list, 1):
            print(f"{i}: {p}")

    def player_choose_pokemon(self) -> pokemon.Pokemon:
        print("👤你的队伍:")
        self.print_pokemon_list(self.player_team)
        while True:
            choice = input("输入宝可梦的编号:")
            if valid_choice(choice, len(self.player_team)):
                chosen_pokemon = self.player_team[int(choice) - 1]
                if chosen_pokemon.alive is True:
                    print(f"👤你选择 {chosen_pokemon.name}")
                    self.current_player_pokemon = chosen_pokemon
                    return chosen_pokemon
                else:
                    print(f"{chosen_pokemon.name} 已经被击到！选择一个另外的宝可梦!")
            else:
                print("无效的选择，请选择一个有效的")

    def computer_choose_pokemon(self) -> pokemon.Pokemon:
        available_pokemon = []
        for pokemon in self.computer_team:
            if pokemon.alive is True:
                available_pokemon.append(pokemon)
        chosen_pokemon = random.choice(available_pokemon)
        print(f"💻 你的对手选择{chosen_pokemon}")
        self.current_computer_pokemon = chosen_pokemon
        return chosen_pokemon

    def game_finished(self) -> None:
        sys.exit()

    def check_game_status(self) -> None:
        player_has_pokemon = False
        for pokemon in self.player_team:
            if pokemon.alive:
                player_has_pokemon = True

        computer_has_pokemon = False
        for pokemon in self.computer_team:
            if pokemon.alive:
                computer_has_pokemon = True

        if not player_has_pokemon and not computer_has_pokemon:
            print("你和对手的宝可梦双双倒下，平局。")
            self.game_finished()
        elif not computer_has_pokemon:
            print("对手的宝可梦全部阵亡，你赢了！")
            self.game_finished()
        elif not player_has_pokemon:
            print("你所有的宝可梦都已阵亡，你输了！")
            self.game_finished()

        if self.current_player_pokemon and not self.current_player_pokemon.alive:
            self.player_choose_pokemon()
        if self.current_computer_pokemon and not self.current_computer_pokemon.alive:
            self.computer_choose_pokemon()

    def player_use_skills(self) -> None:
        if self.current_player_pokemon is None:
            return
        player_pokemon = self.current_player_pokemon
        if (player_pokemon.charging_skill is not None and player_pokemon.charge_turns >= player_pokemon.charging_skill.charge_time):
            print(f"\n{player_pokemon.name} 的蓄力完成了！")
            skill = player_pokemon.charging_skill
            player_pokemon.use_skill(skill, self.current_computer_pokemon)
            player_pokemon.charging_skill = None
            player_pokemon.charge_turns = 0
            return
        print("👤选择一个技能给宝可梦使用")
        skills = self.current_player_pokemon.skills
        for i, skill in enumerate(skills, 1):
            print(f"{i}: {skill}")
        choice = input("👤通过数字来选出你想用的技能:")
        if valid_choice(choice, len(skills)):
            player_skill = self.current_player_pokemon.skills[int(choice) - 1]
            self.current_player_pokemon.use_skill(player_skill, self.current_computer_pokemon)
        else:
            print("👤无效的选择，请选择一个技能")

    def computer_use_skills(self) -> None:
        if self.current_computer_pokemon is None:
            return
        computer_pokemon = self.current_computer_pokemon
        if (computer_pokemon.charging_skill is not None and computer_pokemon.charge_turns >= computer_pokemon.charging_skill.charge_time):
            print(f"\n💻 {computer_pokemon.name} 的蓄力完成了！")
            skill = computer_pokemon.charging_skill
            computer_pokemon.use_skill(skill, self.current_player_pokemon)
            computer_pokemon.charging_skill = None
            computer_pokemon.charge_turns = 0
            return
        computer_skill = random.choice(self.current_computer_pokemon.skills)
        self.current_computer_pokemon.use_skill(computer_skill, self.current_player_pokemon)

    def battle_round_begin(self) -> None:
        if self.current_player_pokemon is None or self.current_computer_pokemon is None:
            return
        self.current_player_pokemon.begin()
        self.current_computer_pokemon.begin()
        self.check_game_status()

    def battle_round(self) -> None:
        if self.current_player_pokemon is None or self.current_computer_pokemon is None:
            return

        print(f"\n👤{self.current_player_pokemon.name} vs 💻 {self.current_computer_pokemon.name}")
        self.current_player_pokemon.apply_effects()
        self.current_computer_pokemon.apply_effects()
        if not self.current_player_pokemon.is_frozen_turn:
            self.player_use_skills()
        else:
            print(f"👤{self.current_player_pokemon.name} 因麻痹无法出招！")
            self.current_player_pokemon.is_frozen_turn = False
        self.computer_use_skills()
        for p in [self.current_player_pokemon, self.current_computer_pokemon]:
            for effect in p.effects[:]:
                effect.decrease_duration()
                if effect.duration <= 0:
                    p.remove_effect(effect)
        self.check_game_status()

    def run(self) -> None:
        self.player_choose_pokemon_team()
        self.computer_choose_pokemon_team(self.all_pokemon)
        print("👤选择你的第一只战斗的宝可梦")
        self.current_player_pokemon = self.player_choose_pokemon()
        self.current_computer_pokemon = self.computer_choose_pokemon()
        while True:
            self.battle_round_begin()
            self.battle_round()


if __name__ == "__main__":
    pokemon1 = pokemon.Bulbasaur()
    pokemon2 = pokemon.PikaChu()
    pokemon3 = pokemon.Raichu()
    pokemon4 = pokemon.Squirtle()
    pokemon5 = pokemon.Charmander()
    all_pokemon = [pokemon1, pokemon2, pokemon3, pokemon4, pokemon5]
    play = Play(all_pokemon)
    play.run()
