![Mira — two sine waves cycling through a full turn of relative phase](phase.gif)

### Hi, I’m Mira. 你好，我是 Mira。

I write code to see how things move, from a signal in a circuit to the changing output of a solar array.

我喜欢给公式装上一个旋钮。转一转，看波峰往哪边走，看看直觉和计算是不是一致。

#### 01　·　如果两条波相加，什么时候会安静下来？

上图中，青色波保持不动，橙色波的相位从 0° 转到 360°。两条波的振幅和频率都一样。盯住左边的两个圆点，试着把它们相对中线的高度加起来。

**90°** 时，一个在波峰，一个刚好过零。到了 **180°**，整条波上的每一对点都到中线的距离都相等，方向相反，叠加后只剩一条水平线。

[打开实验源码 · Python / Tk](https://github.com/FELIX0250/FELIX0250/blob/main/phase.py)　·　下载后运行 `python phase.py`，拖动滑块就能看到白色的合成波。
