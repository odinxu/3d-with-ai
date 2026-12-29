# 一起改进这本书

即使从没写过代码，也欢迎提交 Issue。请写明册号、小节或图号，描述在哪里失去理解，以及希望补上哪一步。遇到实验错误时请附浏览器、输入值、实际输出、预期结果与推导。截图请裁去个人资料。

## 编辑约定

先用一个看得见的游戏问题引入，再解释术语、做可控对照，最后给出读者能转述给 AI 的返工要求和验收方法。写到引擎行为时标出版本、平台与一手来源。明确区分示意、理论预算和设备实测。

- 正文与内嵌实验在 `docs/chapters/NN.html`。保留章节 ID、题号、选项含义与顺序。变更存储结构或题目身份时请提供旧备份迁移测试。
- 目录的书头、阅读组件和搜索索引由 `tools/sync.py` 同步。请勿直接改写 `<!--learn:begin-->` 与 `<!--learn:end-->` 之间的输出。样式和进度逻辑在 `docs/assets/reader.css` 与 `progress.js`。
- 路线、看图练习、交付判断、实战延伸分别对应 `tools/` 下同名 TSV，每册一行，按原字段顺序用制表符分隔。第 25 册的收尾练习在 `tools/交付演练.html`。
- 图片在 `docs/assets/images/册号/序号.扩展名`。程序绘制的 SVG 请修改 `tools/技术插图.py`，材质球对照按需运行 `python3 tools/生成校准球.py`。同步脚本会重新生成图片清单，新增来源请同步更新登记逻辑和 [素材说明](ATTRIBUTION.md)。
- 技术图逐项核对视角、轴向、箭头、比例、单位和图注。提供替代文字，说明素材作者、来源、许可及是否使用 AI。请仅提交有权按[项目许可](LICENSE)分发的内容。

## 本地验证

在项目根目录使用 Python 3.12 和 Chrome。无浏览器时可用下方安装命令。静态检查只需标准库。浏览器测试使用独立配置和临时数据。

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
# 已有 Chrome 可跳过下一行
python3 -m playwright install chrome
python3 tools/sync.py
python3 tests/check.py
python3 tests/quiz.py
python3 tests/reader.py
python3 tools/package.py
```

可在最后一个浏览器测试命令后加旧版目录页路径，如 `python3 tests/reader.py /path/to/old/index.html`，验证旧书生成的模拟记录能否迁移。请勿使用真实读者备份。

## 提交变更

1. 从 main 建立分支，一次聚焦一个问题。按上面步骤同步后检查改动范围，连同生成文件一起提交。再次同步应无新差异。
2. 自测受影响的桌面与窄屏阅读、键盘操作、错题回跳和刷新恢复。视觉改动请附前后截图。勿提交个人备份、访问凭据、安装依赖或离线压缩包。
3. 在 Pull Request 写清读者遇到的问题、修改依据、验证结果和未覆盖的设备。贡献的文字与可授权图像按 CC BY-SA 4.0 共享，代码按 MIT 共享。

## 发布检查

核对版本记录和打包脚本版本，审阅素材来源与许可，确认自动检查通过。解压离线包并断网打开目录，抽查第一局、图片放大与答题。发布站点后在实际子路径复查导航、缓存和备份往返。保留一个旧版备份用于回归。
