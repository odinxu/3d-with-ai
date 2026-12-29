<a href="docs/assets/cover.png"><img src="docs/assets/cover.png" align="right" width="215" alt="封面，机器人从线框平台跳向月亮宝箱"></a>

# 看懂 3D，带 AI 做游戏

**一本面向 AI 时代游戏创作者的三维知识图解手册。**

**[在线阅读与实验](https://odinxu.github.io/3d-with-ai/) · [下载完整离线包](https://github.com/odinxu/3d-with-ai/releases/download/v1.1.0/3d-with-ai-1.1.0.zip) · [版本说明与校验值](https://github.com/odinxu/3d-with-ai/releases/tag/v1.1.0)**

AI 给宝箱换了个月亮图案，正面看着不错，一转到侧面，月亮就变成了长条。该让它重画贴图、修改模型，还是先交一张方格测试图？

这本书从这样的交付现场开始。你会练习看懂结果、说清目标、判断问题、指挥修改，最后用可复现的证据验收游戏。

案例以 [Cocos Creator](https://www.cocos.com/creator) 3.8（一款常用的 3D 与小游戏引擎）为主，核心概念与验收方法同样适用于 Unity 等引擎。

[阅读目录](https://odinxu.github.io/3d-with-ai/index.html) · [前言](https://odinxu.github.io/3d-with-ai/preface.html) · [零基础开篇](https://odinxu.github.io/3d-with-ai/start.html) · [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) · [高清封面](docs/assets/cover.png)

<br clear="both">

## 适合哪些人读，能得到什么

不要求提前掌握高等数学、编程、建模或绘画，也不要求亲自操作 Blender、3ds Max 或 AE。无论你扮演哪个角色，最终都会获得五种核心能力：**看得懂、说得清、能判断、会指挥、能验收**。

| 读者画像 | 你能从这本书得到什么 | 推荐起点与读法 |
| --- | --- | --- |
| **没有 3D 基础的程序员**<br>（后端 / 前端 / 客户端 / 转 3D） | 建立完整的 3D 概念地图（网格、UV、PBR、骨骼、坐标系、管线与性能），避开 Cocos 3.8 与 Unity 跨引擎高频雷区，获得可直接交给 Claude Code / Cursor / Codex 的工程防损护栏、自动化体检思路与 25 道交付判断、250 道参数预测/工程估算题。 | [前言](https://odinxu.github.io/3d-with-ai/preface.html) → [第一局（含 8 条保命铁律与 AGENTS.md 模板）](https://odinxu.github.io/3d-with-ai/first-game.html) → 按需深读 25 册正文、关键代码片段与参数实验 |
| **游戏产品经理** | 听懂美术与程序的专业术语与取舍，评估 AI 生成 3D 资产的返工成本，用「首轮委托 5 要素卡」定清边界，掌握首屏加载、真机留存口径与「12 条上线前总验收单」。 | [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) → 优先连刷「初次交付 + 上线与复测」11 课（或通览 25 册顶部无公式小课与[第 25 册结业 12 条验收单](https://odinxu.github.io/3d-with-ai/chapters/25.html#ai-task)） |
| **游戏策划**<br>（关卡 / 战斗 / 数值） | 把「手感飘、跳不过、打击感差、找不到路」翻译成可验证的参数与对照实验，精准验收起跳窗口、碰撞余量、命中判定与反馈同步、镜头可读性、空间引导与声音提示。 | [纸盒开篇](https://odinxu.github.io/3d-with-ai/start.html) → [第一局（灰盒锁玩法）](https://odinxu.github.io/3d-with-ai/first-game.html) → [07 镜头遮挡（必看）](https://odinxu.github.io/3d-with-ai/chapters/07.html#ai-task) →「玩法与操作」路线（06 / 09 / 12 / 11 / 21 / 10 / 22 / 23 册） |
| **独立游戏开发者**<br>（尤其 3D 微信小游戏独游） | 掌握「用 AI 控成本做资产 + 避开线上真机死法」的独游高性价比妥协线：主包 4 MB 与 200 MB 缓存清理、iOS 高 DPR 与静默闪退、贴片阴影 / 轻量物理取舍、激励视频防刷奖与平台过审红线。 | [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) →「初次交付」+「上线与复测」（原创项目第 15 册可仅看小课）+ 必补 3 处微信真机避坑（[09 轻量物理](https://odinxu.github.io/3d-with-ai/chapters/09.html#ch1) / [21 胶囊](https://odinxu.github.io/3d-with-ai/chapters/21.html#ch2) / [22 音频中断](https://odinxu.github.io/3d-with-ai/chapters/22.html#ch3)）→ 第 25 册 GLB 体检清单 |
| **没有编程经验的游戏爱好者** | 零公式、零代码、不用装专业建模软件，靠折纸盒、拖滑杆和看图练习直观理解 3D 游戏的画面、骨骼、灯光、镜头与物理是如何运作的，看懂一款游戏为什么好玩或哪里穿帮。 | [纸盒开篇（8 分钟）](https://odinxu.github.io/3d-with-ai/start.html) → [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) → 25 册顶部无公式小课（跳过公式与计算题） |
| **想用 AI 做第一款游戏的普通人** | 分清聊天 AI、3D 生成平台与编程 Agent 各自能做什么、不能做什么，直接套用 25 份带防坑约束的返工任务单指挥 AI 迭代，不被漂亮的假截图忽悠，能独立把关最终交付。 | [前言（1 分钟 AI 分工）](https://odinxu.github.io/3d-with-ai/preface.html) → [纸盒开篇](https://odinxu.github.io/3d-with-ai/start.html) → [第一局](https://odinxu.github.io/3d-with-ai/first-game.html) →「初次交付」5 课速通（01 / 07 / 08 / 14 / 25 册） |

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

**商标与非官方关联声明**：本书为独立开源教学手册，与 Cocos / Cocos Creator、Unity、Blender、微信 / WeChat、Khronos / glTF、Tripo、Meshy、Rodin、混元 3D、OpenAI / Codex、GitHub 及文中提及的任何其他引擎、平台或工具厂商均无官方隶属、赞助或背书关系。文中提及的所有商标、产品名与服务名称均归其各自权利人所有，仅用于技术教学、说明与查证。
