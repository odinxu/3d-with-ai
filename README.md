<a href="docs/assets/cover.png"><img src="docs/assets/cover.png" align="right" width="215" alt="封面，机器人从线框平台跳向月亮宝箱"></a>

# 看懂 3D，带 AI 做游戏

**一本面向 AI 时代游戏创作者的三维知识图解手册。**

**[在线阅读与实验](https://odinxu.github.io/3d-with-ai/) · [下载完整离线包](https://github.com/odinxu/3d-with-ai/releases/download/v1.0.0/3d-with-ai-1.0.0.zip) · [版本说明与校验值](https://github.com/odinxu/3d-with-ai/releases/tag/v1.0.0)**

AI 给宝箱换了个月亮图案，正面看着不错，一转到侧面，月亮就变成了长条。该让它重画贴图、修改模型，还是先交一张方格测试图？

这本书从这样的交付现场开始。你会练习看懂结果、说清目标、判断问题、指挥修改，最后用可复现的证据验收游戏。

适合程序员、游戏产品经理、策划、独立开发者、游戏爱好者，以及想用 AI 做出第一款游戏的人。无需编程、绘画、建模或高数基础，也无需亲自操作 Blender、3ds Max 或 AE。案例以 [Cocos Creator](https://www.cocos.com/creator) 3.8（一款常用的 3D 与小游戏引擎）为主，核心概念与验收方法同样适用于 Unity 等引擎。程序员读者可将其作为 3D 概念地图、排查清单与 AI 协作验收规范，配合官方 API 文档使用。

[阅读目录](https://odinxu.github.io/3d-with-ai/index.html) · [前言](https://odinxu.github.io/3d-with-ai/preface.html) · [零基础开篇](https://odinxu.github.io/3d-with-ai/start.html) · [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) · [高清封面](docs/assets/cover.png)

<br clear="both">

## 怎样开始

**普通读者推荐：直接点击上方「在线阅读与实验」即可开始，无需安装任何软件。**

1. **折一次纸盒。** 在开篇拖动滑杆，观察六个面如何合拢。点击三角形内部，找到图片上提供颜色的位置。
2. **玩一次第一局。** 试着重复领取奖励，写下操作顺序，再决定 AI 交来的修复版能否发布。
3. **先走一条短路线。** 从目录选择「初次交付」，依次看 01、07、08、14、25 册。每到一册，先做判断，再对照返工示例。也可以按角色与美术、玩法与操作、上线与复测选课。

<details><summary>需要断网阅读、离线下载或长期固定进度？展开查看</summary>

离线阅读请下载完整离线包，解压后打开 `index.html`。如果下载的是仓库源码，请打开 `docs/index.html`。请保持图片和脚本目录的位置不变。

**希望长期记录进度？** 建议在项目根目录运行下面的命令，每次用同一浏览器打开 [本地目录](http://127.0.0.1:8040/)。阅读本身无需联网或安装游戏引擎。

```sh
python3 -m http.server 8040 --bind 127.0.0.1 --directory docs
```

</details>

## 全书导航

25 册共 355 节，含 120 张静态插图、163 个交互实验（38 个专题交互 + 125 组参数曲线）、25 道交付判断、125 道预测题和 125 道进阶计算题（零基础可跳过公式与计算题）。下表链接直达各册在线阅读页，阅读页内可搜索正文。

| 学习阶段 | 分册 |
| --- | --- |
| 1　模型与实时渲染 | [01 3D 基础图解](https://odinxu.github.io/3d-with-ai/chapters/01.html) · [02 3D 角色绑定与动画图解](https://odinxu.github.io/3d-with-ai/chapters/02.html) · [03 3D 材质与着色器图解](https://odinxu.github.io/3d-with-ai/chapters/03.html) · [04 3D 游戏性能优化图解](https://odinxu.github.io/3d-with-ai/chapters/04.html) · [05 3D 纹理显存与移动端优化图解](https://odinxu.github.io/3d-with-ai/chapters/05.html) |
| 2　空间、镜头与物理 | [06 三维空间、坐标系与游戏数学](https://odinxu.github.io/3d-with-ai/chapters/06.html) · [07 摄像机与投影](https://odinxu.github.io/3d-with-ai/chapters/07.html) · [08 光照、阴影与后处理](https://odinxu.github.io/3d-with-ai/chapters/08.html) · [09 物理引擎、碰撞与射线](https://odinxu.github.io/3d-with-ai/chapters/09.html) |
| 3　场景、特效与行为 | [10 粒子、特效与打击感](https://odinxu.github.io/3d-with-ai/chapters/10.html) · [11 地形、植被与关卡搭建](https://odinxu.github.io/3d-with-ai/chapters/11.html) · [12 游戏 AI、寻路与群体移动](https://odinxu.github.io/3d-with-ai/chapters/12.html) |
| 4　工程、风格与迁移 | [13 游戏运行机制与架构](https://odinxu.github.io/3d-with-ai/chapters/13.html) · [14 三维美术风格与视觉优化](https://odinxu.github.io/3d-with-ai/chapters/14.html) · [15 Unity 向 Cocos 迁移与换皮实战](https://odinxu.github.io/3d-with-ai/chapters/15.html) |
| 5　制作与渲染进阶 | [16 Blender 建模、重拓扑与烘焙](https://odinxu.github.io/3d-with-ai/chapters/16.html) · [17 高级角色动画与重定向](https://odinxu.github.io/3d-with-ai/chapters/17.html) · [18 自定义 Shader 与风格化渲染](https://odinxu.github.io/3d-with-ai/chapters/18.html) · [19 GPU 渲染管线与缓冲](https://odinxu.github.io/3d-with-ai/chapters/19.html) |
| 6　上线、体验与验收 | [20 微信小游戏启动、分包与发布](https://odinxu.github.io/3d-with-ai/chapters/20.html) · [21 游戏 UI 与多设备适配](https://odinxu.github.io/3d-with-ai/chapters/21.html) · [22 空间音频与听觉反馈](https://odinxu.github.io/3d-with-ai/chapters/22.html) · [23 游戏数值与关卡设计](https://odinxu.github.io/3d-with-ai/chapters/23.html) · [24 游戏商业化、留存与数据分析](https://odinxu.github.io/3d-with-ai/chapters/24.html) · [25 AI 资产生产、评测与验收](https://odinxu.github.io/3d-with-ai/chapters/25.html) |

## 继续学习与迁移旧记录

目录的「我的学习记录」显示进度、正确率、待复习错题和历次提交。读完一节后手动标记。每题按最后一次作答计算正确率，未作答不计入，实战单独记录。答对错题后，历史仍然保留。

<details><summary>导出与迁移学习记录（换电脑或浏览器时看）</summary>

- 在旧目录打开「我的学习记录 → 本地保存与备份 → 导出 JSON 备份」（把进度下载成一个小文件）。确认原目录已汇总预期进度，再去新目录选择「合并备份」。重复提交会去重，实战草稿和勾选按最近保存的整份记录恢复。
- 记录留在浏览器本地。换设备、浏览器、域名或端口时请先导出。部分浏览器会隔离直接打开的文件，隐私窗口关闭或清理网站数据也可能丢失进度。
- JSON 含未加密的草稿和答题历史，请保存在私人目录。请勿提交到仓库或贴到 [GitHub 反馈区](https://github.com/odinxu/3d-with-ai/issues)。

</details>

## 项目与发布

| 目录 | 用途 |
| --- | --- |
| [docs](docs/) | 可独立部署的静态阅读站，含章节、图片、实验、学习记录和许可 |
| [tools](tools/) | 路线、题库、图解生成、页面同步与打包 |
| [tests](tests/) | 链接、答题、实验、备份与迁移测试 |
| [editorial](editorial/) | 历次审校记录和[插图清单](editorial/images.tsv) |

维护者可将 GitHub Pages 的发布源设置为 `main` 分支的 `/docs` 目录。发布前按[贡献指南](CONTRIBUTING.md)运行检查，执行 `python3 tools/package.py` 生成可附在 Release 的离线阅读包和校验值。参阅 [CHANGELOG](CHANGELOG.md) 与[首版本地验收](docs/验收/1.0.0/README.md)。

## 参与与授权

欢迎在 [GitHub 反馈区](https://github.com/odinxu/3d-with-ai/issues)提交勘误、看不懂的段落、可复现的反例和新实验。请附册号、节名、观察到的现象和预期结果。

正文、题目和可授权插图采用 [CC BY-SA 4.0](docs/licenses/CC-BY-SA-4.0.txt)，公开分享改编教材须署名、注明改动并以相同或兼容许可共享。代码采用 [MIT](docs/licenses/MIT.txt)。具体边界见 [LICENSE](LICENSE) 和[署名示例与素材说明](ATTRIBUTION.md)。
