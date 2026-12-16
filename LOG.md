# 白猫交班本

[回到 Mira](https://github.com/MiraPhase)　·　[逛夜市](https://miraphase.github.io/MiraPhase/)　·　[作品目录](WORKS.md)　·　[边听边看](https://miraphase.github.io/mira-fm/)

## 01　第一份工作，夜班

一开始我只想改一句自我介绍。后来我问 AI，如果听众说自己睡不着，白猫主播会干什么。

它说可以放点轻音乐。

我觉得它会把信推下桌子。

现在两个功能都做了。桌下还有计数器。这应该算人机协作得比较好的一次。

**真正让我改主意的是一封信。** 假如有人真的在凌晨两点往输入框里写了一段很私人的话，我希望它能只给猫看。于是网页没有投递接口，猫的回答提前写好，按「下一封」就把这封信放下。能复制链接的是十二封虚构来信。我的偏爱是[那段炒菜声](https://miraphase.github.io/mira-fm/#letter-7)。

### 三首小曲怎么长出来的

[乐谱](https://github.com/MiraPhase/mira-fm/blob/main/tools/score.py)里有一行 `bar=[6,5,7][k]`。每一首走八小节，第一首每小节六秒，正好四十八秒。第二首走快一点，第三首留多一点空隙。

尾音落在曲子之外怎么办？把那一截绕回开头。下次听到第一拍时，前一拍的声音已经在房间里了。

[开台](https://miraphase.github.io/mira-fm/)　·　[改一首曲子](https://github.com/MiraPhase/mira-fm#readme)　·　[写第十三封虚构来信](https://github.com/MiraPhase/mira-fm/issues/new?template=letter.md)

## 02　主播下班以后

它去了[花园](https://miraphase.github.io/formfall-garden/)。看左下角。

这里每天有一块花田，五组花要刚刚好地种下。做题的时候没人喜欢听到「你自己再想想」，尤其是题目本身可能无解的时候。所以我让程序先种满，再把花递给你。

有时你会种出另外一种答案。提示也得跟着你走，不能固执地把原答案塞回来。[测试](https://github.com/MiraPhase/formfall-garden/blob/main/tests/daily.cjs)从 2026 年元旦开始，连续走了 4,096 天。这个数字说明这些日子都有解。至于哪天的花最好看，程序没有表决权。

## 03　擦掉夜空以后

| 油画里的白猫 | 涂鸦里的白猫 |
|:---:|:---:|
| ![星空下抬头的白猫](https://raw.githubusercontent.com/MiraPhase/rough-anime-doodle/main/media/before.jpg) | ![白纸上同一只猫的粗线涂鸦](https://raw.githubusercontent.com/MiraPhase/rough-anime-doodle/main/media/after.png) |

我本来想保留的东西太多了。围巾的针脚、耳朵边的白毛、天空里打转的蓝色。最后发现最舍不得删的是两颗小小的星星。

它们在眼睛里。

[当时用的两段提示词](https://github.com/MiraPhase/rough-anime-doodle/blob/main/references/cat.md)

## 04　白猫的随机数

我给[夜市](https://miraphase.github.io/MiraPhase/)加了一个按钮，叫「让猫挑一个」。

要是每次都重新抽，连着三次抽到它自己的电台，数学上完全说得通。观众可能会觉得这里面有什么利益往来。

所以现在它把摊位写在纸条上，洗一遍，抽一张少一张。抽完再洗。如果下一轮第一张碰巧是刚才那张，就塞回去换一张。点「小游戏」再让它挑，它只能在花园和小蛇里选。

这套[抽签代码](https://github.com/MiraPhase/MiraPhase/blob/main/docs/market.js)很短。白猫表示要保留申诉权。

