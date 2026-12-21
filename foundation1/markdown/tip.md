# 笔记
## 1.lambda  

``` python
    def  f(x:int):
        x=5
        return x=5
    a =lambda x:x+1  ##无需加括号，但仍需赋值，引号后面无法跟def一样可以赋值且无法定义类型
       print(a)              ##且需赋值给一个变量
```

``` python
a=lambda x:x if x>0 else 0 ##使用if else语句直接跟在后面
```
什么时候使用它
```python
l=[1,2,3,4]
def map_list(fn,l): ##fn 是一个函数（function)
    result=[]
    for item in l:
        i=fn(item)
        result.append(i)
    return result
## 如果一个函数只需要用一次
##def f(x):
##    return x*2
## l=map_list(f,l)
## print(l)
##那么此时用lambda效果很好,如
    l=map_list(lambda x:x*2,l)
    print(l)
```
#### 总结————————方便   
[知识来源](https://www.bilibili.com/video/BV1At411s7q1/?p=13&spm_id_from=333.1007.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 2.装饰器
### 是为了让一个函数功能扩展并且不改变函数内容
``` python
## 基本格式
def outer(func)
    def x():## 函数名无要求
        print("软件") ##在这上面打出的为函数前触发
        func()
       ##在这打出为函数后触发
    return x ##一定要返回原函数名
@outer 
def send():
    print("wechat")
```
### 以上是最基础的用法
``` python
## 当函数带有参数时
def outer(func)
    def x(to,body):## 此时x与func都需要传参数
        print("软件") ##在这上面打出的为函数前触发
        func(to,body)
       ##在这打出为函数后触发
    return x ##一定要返回原函数名
@outer 
def send(to,body):##此时带有参数
    print("wechat")
##万能参数： 内部函数通常写成 def x(*args, **kwargs):，这样无论原函数有没有参数都不会报错。就不要一直传参数
```

```python 
def outer(func):
    def x(*args, **kwargs):      # 1. 用万能参数接收所有可能的输入
        # ... (在这里写执行前的逻辑，如日志)
        
        result = func(*args, **kwargs) # 2. 执行原函数，并接收它的返回值,没有等于此时就会出错
        
        # ... (在这里写执行后的逻辑)
        
        return result            # 3. 把原函数的返回值交还回去
    return x                     # 4. 返回新的包装函数
@outer 
def send(to,body):##此时带有参数
    print("wechat")
    return 100
```
#### [知识来源](https://www.bilibili.com/video/BV12ukRYCEz9/?p=4&spm_id_from=333.1007.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 3.class
这是老熟人了，在if恋和宝可梦中大量提到
### 示例
``` python
class 遊戲角色:##class就是一个大类，这个里面有各种属性，定义了对象共有的特征和行为。就无需多次创建一样的东西。
    等級 = 1
    經驗值 = 0

    def __init__(self, 姓名, 年齡): ## 作 用：初始化对象。当你创建一个新角色时，这个方法会自动运行
        self.姓名 = 姓名 ## self相当于角色的的意思，使用这个后就会代表“当前正在被创建的这个对象本身”。
        self.年齡 = 年齡

    def 衝鋒(self):
        print(f"{self.姓名}一個箭步衝向了敵人！")

    def 洞察(self):
        print(f"{self.姓名}用敏銳眼光環顧著四周")
class 戰士(遊戲角色):## 在括号里加入已有的class名称，就会继承它原有的属性
    def 攻擊(self):
        print(f"{self.姓名}使出了突刺攻擊！！")        


玩家1 = 遊戲角色("小明", 24)
玩家2 = 遊戲角色("小華", 22)
玩家1.衝鋒()
玩家2.洞察()
```
[知识来源](https://www.bilibili.com/video/BV1AG411M7oj/?spm_id_from=333.1007.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 4.魔法方法  
### 1__new__ 和 __init__：对象的诞生
 __new__(cls, ...)：真正的“构造器”。在实例创建前被调用，负责分配内存并返回一个新对象。一般很少重写，除非需要控制实例的创建过程（如单例模式）。
 __init__(self, ...)：初始化方法。在 __new__ 创建好对象后执行，负责给对象赋初值。它没有返回值。
协同过程：当我们写 obj = MyClass() 时，Python 会先调用 __new__ 创建对象，再把这个对象传给 __init__ 进行初始化。
### 2. __repr__ 和 __str__：对象的字符串表示
这两个方法都用于返回对象的字符串表示，但分工不同：
__repr__(self)：面向开发者/调试。返回的信息应该尽可能精确、无歧义，理想情况下能被 eval() 重建原对象。
__str__(self)：面向终端用户。返回的内容更注重可读性，是人类容易理解的字符串。
调用规则：print() 和 str() 优先调用 __str__；如果没定义 __str__，则会回退调用 __repr__。在交互式命令行直接输入变量名，会调用 __repr__。
### 3. __del__(self)：对象的销毁
可以粗略理解为“析构函数”。当对象即将被垃圾回收释放时调用。
注意：它的触发时机并不绝对可靠（例如对象还有其他引用时，del 不会触发它），因此不建议在里面做关键资源的清理。
### 4. __format__(self, format_spec)：格式化支持
让你的对象支持 f"{obj:x}" 或 format(obj, "x") 语法。通过判断 format_spec 参数，返回不同格式的字符串。
### 5.比较
_eq__(self, other)	==	判断两个对象是否相等
__ne__(self, other)	!=	判断两个对象是否不相等
__lt__(self, other)	<	判断当前对象是否小于 other
__le__(self, other)	<=	判断当前对象是否小于等于 other
__gt__(self, other)	>	判断当前对象是否大于 other
__ge__(self, other)	>=	判断当前对象是否大于等于 other
#### 这个魔法方法真是太多太杂，记不住.....
## 5.oop
### 在面向对象编程（OOP）中，有四大核心特性构成了代码设计的基石：
1.封装：将数据和操作数据的方法绑定在一起，并隐藏内部实现细节，只暴露必要的接口。
2.继承：允许子类复用父类的属性和方法，同时可以扩展或修改特定功能，实现代码复用。
3.多态：同一方法在不同对象上可以有不同的行为表现，让调用者无需关心具体类型。
4.抽象：定义统一的接口规范，强制子类必须实现特定方法，保证系统结构的一致性。
``` python
from abc import ABC, abstractmethod

# ===【抽象】=== 定义抽象基类，强制子类必须实现 speak()
class Animal(ABC):
    # ===【封装】=== 用 _ 前缀标记"受保护"属性
    def __init__(self, name):
        self._name = name

    @abstractmethod
    def speak(self):
        pass

# ===【继承】=== Cat 继承 Animal，自动获得 __init__ 等方法
class Cat(Animal):
    # ===【多态】=== 同一方法名，不同子类有不同实现
    def speak(self):
        return "喵~"

class Dog(Animal):
    def speak(self):
        return "汪汪!"

# 多态演示：同一行代码，不同对象做出不同反应
for pet in [Cat("咪咪"), Dog("旺财")]:
    print(f"{pet._name}: {pet.speak()}")
```
## 6.re正则表达式
### 1. 避免误伤长单词（核心用途）
这是最直接的作用。
场景： 你想在一段文本中统计或高亮单词 "at"（例如介词 "at"）。
问题： 如果你只搜 at，那么 cat、bat、attack、attention 里的 "at" 都会被算进去。
解决： 使用 [^A-Za-z] 限制 "at" 后面不能是字母。
at home -> 匹配成功（后面是空格）。
look at me -> 匹配成功。
attack -> 不匹配（因为 't' 后面紧跟的是 'a'，属于字母，被排除了）。![示例图片](./re正则表达式.png)
### 2. 数据清洗与提取
在处理非结构化文本数据时，用来提取特定的代码、编号或标记。
场景： 假设你有一堆杂乱的文本，里面混杂着像 at001, at-99, at#2 这样的特定编号，但也包含正常的英文句子。
作用： 你可以用这个正则把所有以 "at" 开头且后接数字或符号的特定编号“抓”出来，而忽略掉句子里的普通单词。
### 3.各种用法
#### 1. 行/字符串边界锚点
^：匹配字符串的开头（默认），或在多行模式（m 标志）下匹配每一行的开头。
示例：^at → 匹配以 "at" 开头的行。
$：匹配字符串的结尾（默认），或在多行模式下匹配每一行的结尾。
示例：at$ → 匹配以 "at" 结尾的行。
\A：仅匹配整个字符串的开头（不受多行模式影响）。
\Z：仅匹配整个字符串的结尾（不受多行模式影响）。
\z：严格匹配字符串的绝对结尾（某些引擎支持）。
#### 2. 单词边界锚点
假设我们要搜索 at，我们来看看它在不同环境下的表现：
##### 1. \bat (左边是边界)
含义：要求 at 的左边必须是非单词字符（或者是字符串开头）。
场景：用来找“以 at 开头”的词。
例子：
cat ❌ (左边是 c，也是单词字符，没有边界)
at ✅ (左边是开头，算边界)
at home ✅ (左边是空格，算边界)
--at ✅ (左边是 -，算边界)
###### 2. at\b (右边是边界)
含义：要求 at 的右边必须是非单词字符（或者是字符串结尾）。
场景：用来找“以 at 结尾”的词。
例子：
attack ❌ (右边是 t，也是单词字符，连在一起了)
cat ✅ (右边是结尾，算边界)
hat. ✅ (右边是句号，算边界)
at ✅ (右边是空格，算边界)
##### 3. \bat\b (左右都是边界 —— 最常用！)
含义：要求 at 的左边和右边都必须断开。
场景：全词匹配。这就是你要找的“独立单词 at”。
例子：
I am at home ✅ (前后都是空格)
Look at. ✅ (前空格，后句号)
cat ❌ (左边连着 c)
attack ❌ (右边连着 t)
catalog ❌ (左右都连着)
##### 4. \Bat\B (左右都不是边界 —— 最特殊！)
含义：要求 at 被夹在中间，左右两边必须都是单词字符。
场景：查找包含 at 的长单词的内部，或者排除独立的 at。
例子：
attack ✅ (t 后面是 t，都是单词字符，符合“同流合污”)
catalog ✅ (c 前面是 c，t 后面是 a，完全被包围)
at ❌ (左右都是边界，不符合)
cat ❌ (左边 c 符合，但右边是结尾，断开了，所以不匹配)
hate ✅ (完全被包围)
### 4.总结
1. 基础字符匹配（找什么？）
这部分符号用来指定我们要寻找的具体字符类型。
  
. (万能点)：匹配除了换行符以外的任意单个字符。
实战：a.b 可以匹配 acb、a1b，但匹配不了 a\nb。  

\d (Digit)：专门找数字 (0-9)。
实战：\d\d 可以精准匹配出 12 或 99。  

\w (Word)：找单词字符（包含大小写字母、数字和下划线）。
实战：\w+ 可以匹配出 hello_123 这种典型的变量名。  

\s (Space)：找空白字符（包括空格、Tab键、换行等）。
实战：a\sb 可以匹配 a b 或 a[Tab]b。
2. 位置锚点（在哪找？）
这些符号本身不匹配字符，而是用来“卡位置”，防止误伤。  

^ (行首)：必须出现在字符串或行的最开头。
实战：^\d 只匹配以数字开头的行。  

$ (行尾)：必须出现在字符串或行的最末尾。
实战：\d$ 只匹配以数字结尾的行。
3. 数量量词（要几个？）
用来控制前面的字符到底要重复出现多少次。  

* (星号)：0次、1次或多次（可有可无，多多益善）。
实战：a* 能匹配空字符串、a、aaaa 等。  

+ (加号)：至少 1 次或多次（必须有，多多益善）。
实战：a+ 能匹配 a、aa，但匹配不了空字符串。  

? (问号)：0次或 1 次（非有即无）。
实战：a? 只能匹配空字符串或者单个 a。  

{m,n} (区间)：精确控制重复次数在 m 到 n 次之间。
实战：a{2,4} 只匹配 aa、aaa、aaaa。
[知识来源](https://www.bilibili.com/video/BV1fm411C7fq/?spm_id_from=333.1007.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 7.type hint
###变量与函数的基本标注
这是最直观的用法，格式是 变量名: 类型。
给变量贴标签：
```python
name: str = "Alice"      # 告诉别人 name 是字符串
age: int = 25            # 告诉别人 age 是整数
is_student: bool = True  # 布尔值
```
给函数参数和返回值贴标签：
用 -> 箭头表示返回值类型。
```python
def greeting(name: str) -> str:
    return "Hello " + name
```    
注意： 就算你传了一个数字进去，Python 也不会报错，它依然会照常运行。这个提示主要是为了让你的编辑器（如 VS Code、PyCharm）能给你智能提示。
处理“复杂”类型 (List, Dict)
当你的变量不是简单的数字或字符串，而是列表或字典时，需要引入 typing 模块（Python 3.9+ 可以直接用小写）。
列表 (List)： 需要说明列表里装的是什么。
```python
##这是一个装着整数的列表
scores: list[int] = [100, 98, 95]
##这是一个装着字符串的列表
names: list[str] = ["Tom", "Jerry"]
##字典 (Dict)： 需要说明“键”是什么类型，“值”是什么类型。
##键是字符串，值是整数
user_info: dict[str, int] = {"age": 18, "score": 90}
```
### 总结————(万能公式)def 函数名(参数: 类型) -> 返回类型:
[知识来源](https://www.bilibili.com/video/BV11Z4y1h79y/?spm_id_from=333.788.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 8.列表推导式
### 基础：循环生成
``` python
squares = []
for x in range(10):
    squares.append(x**2)
```
等价于
``` python
squares = [x**2 for x in range(10)]
```
### 进阶：带条件过滤
```pyhton
nums = [1, 2, 3, 4, 5, 6]
# 只有当 x 除以 2 余数为 0 时，才把 x 放入列表
evens = [x for x in nums if x % 2 == 0]
# 结果: [2, 4, 6]
```
### 高级:嵌套循环
```python
flat = []
for row in matrix:      # 第一层循环
    for item in row:    # 第二层循环
        flat.append(item)
```
等价于
```python
flat = [item for row in matrix for item in row]
```
### 总结——————~~装福必备~~
[知识来源](https://www.bilibili.com/video/BV1b54y117KG/?spm_id_from=333.788.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 9.generator 生成器  
### 1. 什么是生成器？
普通函数（return）：像是一个自动售货机。你按一次按钮，它把里面所有的东西（一整个列表）一次性全部吐出来。如果东西太多，可能会撑爆你的内存。
生成器（yield）：像是一个挤牙膏或者传送带。你喊一声（调用一次 next()），它就给你挤一点（返回一个值），然后暂停在那里等你。你再喊一声，它再从上次暂停的地方继续挤。
### 2. 核心关键字：yield
在函数里，只要你把 return 换成了 yield，这个函数就不再是普通函数了，它变成了一个生成器函数。
遇到 yield：函数会返回当前的值，然后挂起（暂停），并记住当前的所有状态（变量在哪、执行到哪一行）。
再次调用：下次调用时，它会从 yield 的下一行继续执行，直到遇到下一个 yield 或函数结束。
### 3. 为什么要用它？
省内存（惰性求值）：如果你要处理 1000 万行日志文件，用列表存会直接让电脑死机。用生成器，内存里永远只占一行数据的空间。
按需生成：用到多少算多少，不浪费计算资源。
![示例](generate1.png)
![示例](generate2.png)
### 4. 怎么触发它？
生成器对象不能像普通列表那样直接打印，你需要用以下方式去“推”它：
使用 next(生成器对象) 手动一步步获取。
使用 for 循环（最常用），Python 会自动帮你不断调用 next()，直到捕获到 StopIteration 异常（即生成器耗尽）。
### 5. 示例
```python
# 1. 工人1：负责“洗苹果”
def 洗苹果(苹果们):
    for 苹果 in 苹果们:
        print(f"🚰 [工人1] 正在洗: {苹果}")
        yield f"{苹果}_已洗净"  # 洗完一个，立刻暂停并传给下一个工人

# 2. 工人2：负责“切块”
def 切块(洗净的苹果们):
    for 苹果 in 洗净的苹果们:
        print(f"🔪 [工人2] 正在切: {苹果}")
        yield f"{苹果}_已切块"  # 切完一个，立刻暂停并传给下一个工人

# 3. 工人3：负责“打包”
def 打包(切好的苹果们):
    for 苹果 in 切好的苹果们:
        print(f"📦 [工人3] 正在打包: {苹果}")
        yield f"{苹果}_已打包"  # 打包完成，准备出厂！

# 4. 准备原材料
果园 = ["苹果1", "苹果2", "苹果3"]

# 5. 组装流水线（注意：这里只是组装机器，根本还没开始干活！）
print("🏗️ 正在组装流水线...\n")
流水线 = 打包(切块(洗苹果(果园)))

# 6. 启动流水线（for 循环开始疯狂喊 next() 催更）
print("🚀 流水线启动，开始处理数据：")
for 最终产品 in 流水线:
    print(f"🎉 [出库] 拿到最终产品: {最终产品}\n")
```
```
##运行结果
🚰 [工人1] 正在洗: 苹果1
🔪 [工人2] 正在切: 苹果1_已洗净
📦 [工人3] 正在打包: 苹果1_已洗净_已切块
🎉 拿到最终产品: 苹果1_已洗净_已切块_已打包

🚰 [工人1] 正在洗: 苹果2
🔪 [工人2] 正在切: 苹果2_已洗净
📦 [工人3] 正在打包: 苹果2_已洗净_已切块
🎉 拿到最终产品: 苹果2_已洗净_已切块_已打包

🚰 [工人1] 正在洗: 苹果3
🔪 [工人2] 正在切: 苹果3_已洗净
📦 [工人3] 正在打包: 苹果3_已洗净_已切块
🎉 拿到最终产品: 苹果3_已洗净_已切块_已打包
```
[知识来源](https://www.bilibili.com/video/BV1aK4y1k7jZ/?spm_id_from=333.788.top_right_bar_window_history.content.click&vd_source=8020fe2bb37bf21073763240b5ab2b13)
## 10.字典与列表
### 1. 列表（List）：万能的“数据收纳盒”
长什么样：用方括号 [] 包裹，元素之间用逗号分隔。例如：my_list = [1, "文本", True]
核心特性：
有序且可变：你可以随时修改、添加或删除里面的元素。
允许重复：同一个列表里可以装多个相同的值。
混合类型：什么都能装（数字、字符串、甚至嵌套字典）。
高频操作：
append(元素)：在末尾追加元素。
pop(索引)：移除并返回指定位置的元素（默认是最后一个）。
切片魔法：my_list[1:5] 截取一段，my_list[::2] 隔一个取一个。
### 2. 字典（Dict）：极速检索的“智能档案柜”
长什么样：用大括号 {} 包裹，以“键:值 (Key:Value)”的形式存在。例如：user = {"name": "小明", "age": 25}
核心特性：
键(Key)必须唯一且不可变：通常用字符串或数字做键，不能重复。
值(Value)任意：可以是任何数据类型。
查找极快：底层是哈希表，不管字典多大，通过键找值的速度都是瞬间的（O(1)）。
高频操作：
user["name"]：直接获取值（但如果键不存在会报错）。
user.get("phone", "未知")：安全获取，键不存在时返回默认值，绝不报错。
items()：批量遍历字典的神器，例如 for key, value in user.items():。
### 3.列表示例
```python
##1. 创建列表
scores = [85, 92, 78, 92, 88]

##2. 常用操作
scores.append(95)           # 在末尾添加成绩
scores.insert(0, 100)       # 在索引0的位置插入100
scores.remove(78)           # 删除第一个出现的78
last_score = scores.pop()   # 弹出并返回最后一个元素（95）

##3. 切片操作
top_three = scores[:3]      # 获取前三个成绩
step_two = scores[::2]      # 每隔一个取一个

##4. 列表推导式
## 筛选出所有及格（>=60）的成绩，并加5分
new_scores = [s + 5 for s in scores if s >= 60]

print(f"原始成绩: {scores}")
print(f"新成绩: {new_scores}")
```
### 4.字典示例
```python
## 1. 创建字典
user = {
    "name": "小明",
    "age": 25,
    "skills": ["Python", "SQL"]
}
## 2. 安全获取（避免键不存在时报错）
phone = user.get("phone", "未填写")   ## 键不存在，返回"未填写"
name = user.get("name", "未知")       ## 键存在，返回"小明"
## 3. 增删改
user["email"] = "xm@test.com"         ## 新增键值对
user["age"] = 26                      ## 修改已有键的值
del user["skills"]                    ## 删除某个键
## 4. 遍历字典（最常用）
for key, value in user.items():
    print(f"{key}: {value}")
```
### 5.组合使用
```python

employees = [
    {"name": "张三", "role": "admin"},
    {"name": "李四", "role": "member"}
]


admins = []
for emp in employees:
    if emp["role"] == "admin":
        admins.append(emp)

print(admins)
```
