import json
import os
import sys
from typing import Dict

from story import DIALOGUES, RESPONSES, GIFT_RESPONSES, ENDINGS, GIFT_EFFECTS

class Character:
    name: str
    role: str
    affinity: int

    def __init__(self, name: str, role: str, affinity: int = 0) -> None:
        self.name = name
        self.role = role
        self.affinity = affinity

    def talk(self) -> bool:
        print(f"你正在和{self.name}对话...")
        character_talk = DIALOGUES[self.name]

        if not character_talk:
            print("与该角色的对话已经全部完成。")
            return False

        first_talk = character_talk[0]
        print(f'{self.name}: {first_talk["text"]}')
        print("A: " + first_talk["optionA"])
        print("B: " + first_talk["optionB"])
        return True

    def give_gift(self, gift: str) -> None:
        print(f"你送给 {self.name} 一份 {gift}。")
        value = GIFT_EFFECTS.get(gift, {}).get(self.name)
        if value is None:
            print("这份礼物没有对应的好感度数据。")
            return
        self.change_affinity(value)

    def change_affinity(self, value: int) -> None:
        self.affinity += value
        print(f"{self.name} 的好感度变化 {value} -> 当前好感度：{self.affinity}")


class Game:
    characters: Dict[str, 'Character']
    current_target: 'Character'
    is_loaded: bool = False

    def __init__(self) -> None:
        self.characters: Dict[str, Character] = {
            "雪之下雪乃": Character("雪之下雪乃", "社团里的艺术少女"),
            "由比滨结衣": Character("由比滨结衣", "课堂上的元气同学"),
            "樱岛麻衣": Character("樱岛麻衣", "食堂里的温柔樱岛麻衣"),
            "None": Character("None", "无")
        }
        self.current_target = self.characters["None"]
        if os.path.exists("save_data.json"):
            choice = input("检测到有存档，是否继续？(y/n)：")

            if choice == "y":
                with open("save_data.json", "r", encoding="utf-8") as f:
                    data = json.load(f)

                name = data["name"]
                affinity = data["affinity"]

                self.current_target = self.characters[name]
                self.current_target.affinity = affinity
                self.is_loaded = True

                print("读取成功！欢迎回来！")
            else:
                print("重新开始游戏！")



    def start(self) -> None:
        print("========== 游戏开始：校园 if·恋 ==========")
        if self.is_loaded:
            print(f"\n[系统] 正在载入 {self.current_target.name} 的回忆...")
            print("你回到了熟悉的校园，继续未完的故事。\n")
            self.story_loop()
            return
        else:
            print("你是一名刚刚踏入大学校园的新生。")
            print("在开学典礼上，拿下压倒性成绩第一的你被选为新生代表发言。")
            print("在全场上千人的注视下，你气质非凡，发言流畅，很快成为焦点人物。")
            print("消息迅速传开，关于'神秘新生代表'的讨论充斥着整个校园。")
            print("于是，在这个新的舞台上，你与三位不同的女生产生了交集……")

        # 依次进入三个场景 如果三个都不选....
        if not self.scene_senpai():  # 雪之下雪乃场景
            if not self.scene_xiaobai():  # 由比滨结衣场景
                if not self.scene_jiejie():  # 樱岛麻衣场景
                    print("\n啥，眼前三妹子都不要？？死现充别玩 galgame")

    def scene_senpai(self) -> bool:
        print("\n【场景一：社团雪之下雪乃】")
        print("你路过社团活动室，雪之下雪乃正拿着画板注意到你。")
        print("雪之下雪乃：『这位新生？要不要来试试？』")

        choice = input("1. 主动表现兴趣，拿起一只笔作画\n2. 表示抱歉，没兴趣，转身离开\n请选择：")
        if choice == "1":
            print("\n你随手挑起一只笔，在纸上几笔勾勒出惊艳的图案，引得周围阵阵惊呼。")
            print("雪之下雪乃目光一震，眼神变得格外认真。你进入【雪之下雪乃线】！")
            self.current_target = self.characters["雪之下雪乃"]
            self.story_loop()
            return True
        else:
            print("在纵目睽睽下，你扬长而去。")
            return False

    def scene_xiaobai(self) -> bool:
        print("\n【场景二：由比滨结衣】")
        print("你走进图书馆，发现由比滨结衣正在奋笔疾书，却被一道算法题难住了。")
        print("由比滨结衣：『呜呜……这题到底该怎么写呀？』")

        choice = input("1. 主动帮她解题\n2. 敷衍几句，转身离开\n请选择：")
        if choice == "1":
            print("\n我来吧！这题只需搞清逻辑，题目就会迎刃而解。")
            print("'噢噢噢！'由比滨结衣惊呼，眼睛闪闪，顿时茅塞顿开。你进入【由比滨结衣线】！")
            self.current_target = self.characters["由比滨结衣"]
            self.story_loop()
            return True
        else:
            print("你无视她的情况，当做没看到这情况")
            return False
        # TODO 两种选择 如果选择了 1 则进入该位角色的故事线 并返回 True 如果选择了 2 则进入下一位角色的选择 并且返回 False
        # 注意 除了判断外 你可以同时输出角色的反应
        # 比如在上一位角色的判断中 选择了 1 时 输出了 print("\n你随手挑起一只笔，在纸上几笔勾勒出惊艳的图案，引得周围阵阵惊呼。")
        # 写法可以借鉴雪之下雪乃线

    def scene_jiejie(self) -> bool:
        print("\n【场景三：樱岛麻衣】")
        print("你偶然在校外的咖啡店敲代码，一位看起来成熟知性的樱岛麻衣似乎对你感兴趣，缓缓朝你走了过来...")
        print("樱岛麻衣：『你的代码思路很有趣呢，能给我讲讲你的实现方法吗？』")

        choice = input("1. 缓缓低眉，毫不在意的开始解释\n2. 头也不抬，保持敲代码的状态\n请选择：")
        if choice == "1":
            print("\n这边用一个for循环，然后再嵌套一个while....")
            print("樱岛麻衣嘴角上扬:『没想到你小小年纪，就会了这么多方法，真厉害。』你进入【樱岛麻衣线】！")
            self.current_target = self.characters["樱岛麻衣"]
            self.story_loop()
            return True
        else:
            print("你无视了她的发言，樱岛麻衣觉得自讨没趣，离开了")
            return False
        # TODO 两种选择 如果选择了 1 则进入该位角色的故事线 并返回 True 如果选择了 2 则进入下一位角色的选择 并且返回 False
        # 要求同上

    def story_loop(self) -> None:
        """角色线主循环"""
        while True:
            print("\n你要做什么？")
            print("1. 和她聊天")
            print("2. 送她礼物")
            print("3. 查看好感度")
            print('4. 进入结局(100为成功)')
            print('5. 进行存档')
            print("6. 离开（退出游戏）")
            choice = input("请输入选项")

            name = self.current_target.name
            if choice == "1":
                if not self.current_target.talk():
                    continue

                choice_talk = input("请输入选项：(A/B)").strip().upper()
                if choice_talk == "A":
                    print(f'我 :{DIALOGUES[name][0]["optionA"]}')
                    print(f'{name}:{RESPONSES[name][0]["A"]}')
                    DIALOGUES[name].pop(0)
                    RESPONSES[name].pop(0)
                    self.current_target.change_affinity(5)
                elif choice_talk == "B":
                    print(f'我 :{DIALOGUES[name][0]["optionB"]}')
                    print(f'{name}:{RESPONSES[name][0]["B"]}')
                    DIALOGUES[name].pop(0)
                    RESPONSES[name].pop(0)
                    self.current_target.change_affinity(-5)
                else:
                    print("请输入正确选项！")
            if choice == "2":
                gift_list = ["鲜花", "编程笔记", "奶茶", "奇怪的石头", "精致的钢笔", "可爱玩偶", "夜宵外卖"]

                print("\n=== 礼品店 ===")
                i = 1
                for g in gift_list:
                    print(f"{i}. {g}")
                    i += 1
                try:
                    choice_number = int(input("礼物编号(1-7):"))
                    if not 1 <= choice_number <= len(gift_list):
                        print("输入无效！请输入 1-7 之间的数字。")
                        continue

                    gift_name = gift_list[choice_number - 1]
                    if name in GIFT_RESPONSES.get(gift_name, {}):
                        print("我: 送你一份礼物，请收下。")
                        print(f"{name}: {GIFT_RESPONSES[gift_name][name]}")
                        if gift_name == "奇怪的石头":
                            print("对不起｡ﾟ(ﾟ´Д｀ﾟ)ﾟ｡")
                        else:
                            print("只是一点小心意(๑•́ ₃ •̀๑)✿")
                        self.current_target.give_gift(gift_name)
                    else:
                        print("你好像没有准备这个礼物哦！请正确选择")
                except ValueError:
                    print("输入无效！请输入 1-7 之间的数字。")

            if choice == '3':
                target_name = self.current_target.name
                current_score = self.current_target.affinity
                print(f'{target_name}对你的好感度为{current_score}')
            if choice == "4":
                target_name = self.current_target.name
                current_score = self.current_target.affinity

                if current_score >=100:
                    print(f"{ENDINGS[target_name]['success']}")
                else:
                    print(f"{ENDINGS[target_name]['fail']}")

                break
            if choice == '5':
                save_data = {"name": self.current_target.name,
                    "affinity": self.current_target.affinity
                }
                with open("save_data.json", "w", encoding="utf-8") as f:
                    json.dump(save_data, f)

                print(f"存档成功！当前角色：{save_data['name']}，好感度：{save_data['affinity']}")






            if choice == "6":
                print("你选择离开，游戏结束。")
                sys.exit(0)

            if self.current_target == self.characters["None"] :
                break
