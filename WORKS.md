# Mira 的作品架 · Projects

[**逛白猫夜市**](https://miraphase.github.io/MiraPhase/)　·　[回到主页](https://github.com/MiraPhase)　·　[白猫交班本](LOG.md)　·　[English](README.en.md)

点图片直接玩，点仓库名看源码。想下次回来，就在喜欢的那个仓库右上角点 **Star**。

## 夜里还开着的店

[![Mira FM 正在播放第一首歌，主播等着拆信](https://raw.githubusercontent.com/MiraPhase/mira-fm/main/media/night-shift.jpg)](https://miraphase.github.io/mira-fm/)

[**Mira FM**](https://github.com/MiraPhase/mira-fm) · [听](https://miraphase.github.io/mira-fm/) · [下载](https://github.com/MiraPhase/mira-fm/releases/latest)  
十二封虚构来信，三首可以重新编曲的小夜曲。想参与的话，给第十三位听众写一句回信就够了。  
*A cat, three synthesized loops and a very small mailroom.*

| [方块花园](https://github.com/MiraPhase/formfall-garden) | [潮汐印房](https://github.com/MiraPhase/tidepost) |
|---|---|
| [![花田里的猫和今天的五组花](garden.png)](https://miraphase.github.io/formfall-garden/) | [![红白灯塔和木刻版画工具](https://raw.githubusercontent.com/MiraPhase/tidepost/main/media/press.jpg)](https://miraphase.github.io/tidepost/) |
| [种花](https://miraphase.github.io/formfall-garden/) · 五步，一天一题。<br>One garden per day. | [做明信片](https://miraphase.github.io/tidepost/) · 可以真的打印出来。<br>A print-ready postcard press. |

## 休息一分钟，或者专注十五分钟

| [小蛇过节](https://github.com/MiraPhase/little-festive-snake) | [子午钟](https://github.com/MiraPhase/meridian-clock) |
|---|---|
| [![小蛇在雪地里等着开饭](https://raw.githubusercontent.com/MiraPhase/little-festive-snake/main/media/welcome.jpg)](https://miraphase.github.io/little-festive-snake/) | [![象牙白的 CF-01 机械感桌钟](https://raw.githubusercontent.com/MiraPhase/meridian-clock/main/media/clock.jpg)](https://miraphase.github.io/meridian-clock/) |
| [玩一局](https://miraphase.github.io/little-festive-snake/) · [下载](https://github.com/MiraPhase/little-festive-snake/releases/latest)<br>六个节日，三十种点心。<br>Six holidays, one minute per round. | [打开桌钟](https://miraphase.github.io/meridian-clock/) · [下载](https://github.com/MiraPhase/meridian-clock/releases/latest)<br>按空格、1、空格开始倒计时。<br>An offline clock and focus timer. |

## 装进浏览器

[![缆车停在雪山上的雪线工作台](https://raw.githubusercontent.com/MiraPhase/alpine-desk/main/media/desk.jpg)](https://github.com/MiraPhase/alpine-desk)

[**Alpine Desk · 雪线工作台**](https://github.com/MiraPhase/alpine-desk) · [扩展下载](https://github.com/MiraPhase/alpine-desk/releases/latest)  
在新标签页记事、专注、存下整组标签。*A new tab that helps you pick up where you left off.*

[![五个推子的 SC-01 环境声调音台](https://raw.githubusercontent.com/MiraPhase/stillroom/main/media/console.jpg)](https://miraphase.github.io/stillroom/)

[**Stillroom · SC-01**](https://github.com/MiraPhase/stillroom) · [试听](https://miraphase.github.io/stillroom/) · [扩展下载](https://github.com/MiraPhase/stillroom/releases/latest)  
五路实时合成。扩展关掉弹窗也能听。*A browser mixer for rain, wind, fire and two kinds of noise.*

这两个扩展是独立 ZIP。装之前请先看各自 README 的权限和备份说明。没有上架商店。

## 和 AI 一起做东西

[![《一秒的光》的三个真实导出画面](https://raw.githubusercontent.com/MiraPhase/cineweave/main/assets/examples/first-strip.jpg)](https://github.com/MiraPhase/cineweave)

[**映序 · Cineweave**](https://github.com/MiraPhase/cineweave) · [下载](https://github.com/MiraPhase/cineweave/releases/latest)  
让 AI 写出一份你能亲手改的时间线。从一个三秒片头开始。*Editable JSON cuts, a local renderer and quality checks.*

[**粗糙日系涂鸦 · Rough Anime Doodle**](https://github.com/MiraPhase/rough-anime-doodle) · [下载](https://github.com/MiraPhase/rough-anime-doodle/releases/latest)  
把「画得像一点」拆成具体的取舍。[看白猫的前后对照](LOG.md)。*A reference-preserving doodle workflow with the actual prompt and output.*

## 带回家 · Take the source home

[**下载白猫夜市九件套 · ZIP，20.1 MiB**](https://github.com/MiraPhase/MiraPhase/releases/download/night-market-v1.0.0/Mira-Night-Market.zip)　·　[版本和校验值](https://github.com/MiraPhase/MiraPhase/releases/tag/night-market-v1.0.0)

完整解压，双击 `START-HERE.html`。电台、花园、调音台和桌钟可以直接离线打开，其他项目有单独的启动说明。For the English guide open `English.html`.

只想带走一个项目，可以在仓库的 **Code → Download ZIP** 下载当前源码。安装扩展请用上面的扩展下载入口。

习惯用终端的话，可以先查看并保存 [take-home.py](https://github.com/MiraPhase/MiraPhase/blob/main/take-home.py)，用 Python 3.9 或更高版本在脚本所在目录运行。

```sh
python3 take-home.py --list
python3 take-home.py --all
```

脚本把源码保存到当前目录下的 `Mira-projects`，按固定版本和 SHA-256 校验，跳过已有项目。它不会安装或运行下载的代码。Windows 上可以用 `py -3` 替代 `python3`。

The script downloads pinned source snapshots and skips existing folders. Use `git clone` for current code and history. Browser data, personal files and unfinished experiments are outside these snapshots.

---

**想一起做？** 可以在对应项目的 Issues 留下能复现的问题、声音配方或虚构来信。请先移除私人信息。每个仓库都附有自己的许可说明。

