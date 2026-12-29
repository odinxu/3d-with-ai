# SPDX-License-Identifier: MIT
"""用 Python 标准库同步公共阅读组件。直接运行本文件，不依赖工作目录。"""
import json, re, html, sys
sys.dont_write_bytecode=True
from 技术插图 import redraw
from pathlib import Path

root = Path(__file__).resolve().parent
folder = root.parent/'docs'
index = folder / 'index.html'
routes = (root/'入门路线.tsv').read_text().strip().splitlines()

def strip(s):
    return re.sub(r'<!--learn:begin-->.*?<!--learn:end-->', '', s, flags=re.S)

def wrap(s):
    return '<!--learn:begin-->'+s+'<!--learn:end-->'

def render(s, number, data):
    s = re.sub(r'<body id="top"(?: data-volume="\d+")?>',f'<body id="top" data-volume="{number}">',s)
    base='../' if number else ''
    s = s.replace('</style>','</style>'+wrap(f'<link rel="stylesheet" href="{base}assets/reader.css">'),1)
    payload = json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    block = '<script type="application/json" id="course-data">'+payload+'</script><script src="'+base+'assets/progress.js"></script>'
    return s.replace('</html>',wrap(block)+'</html>') if not number else s.replace('</body>',wrap(block)+'</body>')

def question_context(s,number):
    # 取各题对应的实验小节，保留原章节、成绩标识和解题折叠框。
    hints=[]
    for section in re.findall(r'<section id="[^"]+">(.*?)</section>',s,re.S):
        if 'class="study"' not in section:
            continue
        formula=re.findall(r'<p class="formula">(.*?)</p>',section,re.S)[-1]
        extra={
            (1,3):'倍率填 50% 时，乘数用 0.5。',
            (2,3):'w 是前臂影响权重，前臂候选坐标要保留符号。',
            (3,3):'这里 N·H 为夹角的余弦。',
            (4,5):'宽高分别乘缩放比例，最后除以一百万。',
            (7,5):'远裁剪面 200 米，采用常规透视与 16 位均匀深度编码，分母用 65535。',
            (8,1):'单位向量的点积为入射夹角的余弦。',
            (10,3):'先将毫秒除以 1000 换成秒。',
            (14,4):'四档包括最暗和最亮两端，间距为 100% 的三分之一。',
            (15,3):'半径用厘米输入，换成米后再求周长。',
            (15,4):'速度误差以厘米每秒输入，最后除以 100 换算为米。',
            (17,5):'保留高度差的正负号。',
            (18,3):'中心为 50%，左右各取一个过渡半宽。',
            (19,1):'将像素数除以 1000。',
            (21,4):'视口从左边界延伸到屏幕 X = 1200。',
            (21,5):'死区外用输入减死区，再除以 100 减死区的差，最后换成百分比。',
            (22,2):'把幅度比换算为 20 × log₁₀(幅度比)。',
            (22,5):'每 MiB 是 1,048,576 字节。',
            (23,1):'结果由秒乘 1000 换算为毫秒。',
            (23,2):'求出下降时刻 t 后，再乘水平速度得到下降交点距离。',
            (24,5):'对照组比例为 30%，求百分点，最后乘 100。'
        }.get((number,len(hints)+1),'')
        hints.append(wrap(f'<p class="given">本题采用　{formula}。{extra}</p>'))
    assert len(hints)==s.count('class="solve"')==5
    prompts=iter(hints)
    return re.sub(r'(<div class="solve"[^>]*><h3>.*?</h3>)',lambda m:m[1]+next(prompts),s,flags=re.S)

home = re.sub('<title>.*?</title>', '<title>看懂 3D，带 AI 做游戏 · 全书目录</title>', strip(index.read_text()),count=1)
files = re.findall(r'<a href="([^"]+)" data-key=',home)
visuals=(root/"看图练习.tsv").read_text().splitlines()
cases=(root/'交付判断.tsv').read_text().splitlines()
assert len(files)==len(routes)==len(cases)==len(visuals)==25
bridges=(root/"实战延伸.tsv").read_text().splitlines()
assert len(bridges)==25
tracks=[
 ('初次交付', {1:'木箱贴图',7:'镜头遮挡',8:'落地阴影',14:'敌我辨认',25:'礼盒验收'}),
 ('角色与美术', {2:'袖子拉丝',17:'脚底打滑',3:'整排发亮',16:'武器轮廓',18:'护盾残影',19:'玻璃穿插'}),
 ('玩法与操作', {6:'车灯转向',9:'卡在门口',12:'人群堵塞',11:'路标难找',21:'双指冲突',10:'打空误报',22:'声音方向',23:'断桥太难'}),
 ('上线与复测', {13:'重复发奖',4:'森林卡顿',5:'切关退出',20:'首屏点不动',15:'换壳手感',24:'广告效果'})]
assert sorted(n for _,track in tracks for n in track)==list(range(1,26))
def paths():
    return ''.join('<p><b>'+name+'</b>　'+''.join(f'<a href="{files[i-1]}#ai-task">{i:02} {label}</a>' for i,label in route.items())+'</p>' for name,route in tracks)

catalog, pages = [], []
for no,(file,line) in enumerate(zip(files,routes),1):
    target=folder/file
    s=redraw(strip(target.read_text()),no)
    s=question_context(s,no)
    ids=re.findall(r'<section id="([^"]+)"',s)
    order,question,task,review=line.split('\t')
    basic=[ids[int(j)-1] for j in order.split(',')]
    name,route=next((name,route) for name,route in tracks if no in route)
    catalog.append(dict(file=file,sections=ids,basic=basic,track=list(route)))
    labels=dict(re.findall(r'<a href="#([^"]+)">[0-9]+　([^<]+)</a>',s))
    assert all(k in labels for k in basic)
    question,task,review=map(html.escape,(question,task,review))
    prefix='../'
    toc=''.join(f'<a href="#{k}">{ids.index(k)+1} · {labels[k]}</a>' for k in basic)
    step=list(route).index(no)+1
    onward=f'<a href="{prefix}index.html">路线结束 · 回目录复习 →</a>'
    if step<len(route):
        nxt=list(route)[step]
        onward=f'<a href="{prefix}{files[nxt-1]}#ai-task">下一课 · {nxt:02} {route[nxt]} →</a>'
    right,scene,lesson,prompt,*choices,reply=map(html.escape,cases[no-1].split('\t'))
    assert len(choices)==6 and right in ('A','B','C')
    catalog[-1]["search"]=route[no]+" "+question+" "+scene
    buttons=''.join(f'<button type="button" data-answer="{int(c==right)}" data-why="{why}">{c}　{label}</button>' for c,label,why in zip('ABC',choices[::2],choices[1::2]))
    pos,look,answer=visuals[no-1].split('\t')
    ref=ids[int(pos)-1] if pos!='封面' else 'cover'
    if ref=='cover':
        s=s.replace('<figure>','<figure id="cover">',1) if 'id="cover"' not in s else s
    assert '<img ' in s.split(f'id="{ref}"')[1].split('</figure>')[0]
    bridge=bridges[no-1]
    finale=(root/'交付演练.html').read_text() if no==25 else ''
    prereq = ''
    if no in (2, 13):
        prereq = '<small>课前提示：如尚未了解网格、贴图与 UV，建议先花 8 分钟看<a href="../start.html">纸盒开篇</a>或<a href="01.html#ai-task">第 01 册小课</a>。</small>'
    elif no == 6:
        prereq = '<small>课前提示：建议先花 5 分钟玩完<a href="../first-game.html">《第一局》</a>熟悉月亮礼盒灰盒验收，或先看<a href="../start.html">纸盒开篇</a>、<a href="01.html#ai-task">第 01 册小课</a>。</small>'
    elif no == 15:
        prereq = '<small>提示：若你是从零原创的 Cocos 项目（非 Unity 迁移或换皮），看完本页小课可直接跳至<a href="24.html#ai-task">第 24 册</a>。若涉及跨引擎迁移，排期须额外计入坐标系、Shader、物理与 UI 重写。</small>'
    eng_hints = {
        1: '先对输入 GLB 运行 <code>npx @gltf-transform/cli validate box.glb</code> 与 <code>inspect</code>。若环境可用 Blender CLI，再用无头 <code>bpy</code> 脚本导出白模、方格、成品三图与开合预览，否则输出检查报告与操作步骤。',
        2: '先用 <code>pygltflib</code> 或无头 <code>bpy</code> 检查 <code>JOINTS_0</code> 与 <code>WEIGHTS_0</code>，列出未归一化顶点、超 4 骨影响顶点及被腰骨误牵引的袖口顶点。若可用 Blender CLI，再无头渲染三姿与屈肘视频。',
        4: '编写固定机位巡航脚本与帧耗时采样器（输出平均帧时、P95/P99 慢帧与 Draw Call 日志），并提供三档独立开关，仅改脚本与配置不破坏原资产。',
        5: '编写包体与贴图显存估算脚本，在切关逻辑中插入常驻、峰值与低谷周期打点日志，供真机往返三次后分析。',
        12: '先写无头网格寻路与避让仿真单测（覆盖单人过门、两队对冲、临时关门再开，断言规定时间内到达且 0 死锁），再输出可视化回放。',
        13: '编写不依赖引擎的结算单测（进退 5 次、同局重放 10 次、新局再领，附一条故意破坏去重的反向用例），并静态扫描 <code>on/off</code> 配对。',
        16: '先对斧头跑面数、UV、缩放与法线检查（<code>@gltf-transform/cli inspect</code>）。若可用 Blender CLI，再用无头 <code>bpy</code> 脚本补全厚度，并渲染白模、棋盘格和侧光图。',
        20: '编写构建产物扫描脚本（检查主包、分包与首关非必需资源依赖）和启动四节点（首屏、按键、收到、起跳）打点器。',
        21: '先用 Playwright 在短屏、长屏与横竖屏视口自动截屏、检查按钮包围盒重叠与安全框，并合成双指 <code>TouchEvent</code> 与 <code>visibilitychange</code> 切后台测试。',
        22: '先用 <code>ffprobe</code> 检查 3D 定位音效均为单声道 Mono 并统计解码内存，编写声像增益单测验证左右声道能量比。',
        24: '交付可复现的 Python/Node 统计脚本与固定随机种子模拟数据，自动断言重复回执去重与随机分组分母一致性。',
        25: '先跑 <code>npx @gltf-transform/cli</code> 的 <code>validate</code> 与 <code>inspect</code>，再按需生成无头 <code>bpy</code> 多角度渲染脚本，最后写重复触碰不重复发奖单测。',
    }
    eng_extra = f'专项自动体检：{eng_hints[no]}<br>' if no in eng_hints else ''
    eng_block = (
        f'{eng_extra}'
        '工程护栏：开始前先确认 <code>git status</code> 干净或记录回退 commit，本轮仅改最小相关文件。'
        '禁止直接手改 <code>.scene</code>、<code>.prefab</code> 或 <code>.unity</code> 长序列化文件，也不要无故删改 <code>.meta</code>。'
        '改 Cocos 3.8 TS 前先查 <code>temp/declarations/cc.d.ts</code> 并跑通 <code>tsc --noEmit</code>。'
        '代码或数据任务请贴出原始命令、CLI 输出与至少一条应触发失败的反向用例。'
    )
    viewer_tip = '<small>零安装自查小窍门：没装 Blender 或 Cocos 也能验货。从 Tripo、Meshy 或腾讯混元 3D 下载 <code>.glb</code> 后，拖进浏览器免费在线 glTF 查看器，就能 360° 检查背面、线框与贴图。</small>' if no in (1, 25) else ''
    if no == 25:
        onward = f'<a href="{prefix}chapters/13.html#ai-task">下一阶段 · 上线与复测（13 册）→</a><a href="{prefix}first-game.html">回到第一局开工 →</a>'
    elif step < len(route):
        nxt = list(route)[step]
        onward = f'<a href="{prefix}{files[nxt-1]}#ai-task">下一课 · {nxt:02} {route[nxt]} →</a><a href="{prefix}start.html">回到纸盒实验</a>'
    else:
        onward = f'<a href="{prefix}index.html">路线结束 · 回目录复习 →</a><a href="{prefix}start.html">回到纸盒实验</a>'
    guide=f"""<div id="save-warning" hidden></div>
<div class="book-progress" id="ai-task">
<small>无公式小课　/　{name}　{step} / {len(route)}　 ·　<a href="{prefix}index.html">换路线</a></small>
{prereq}<h2 class="task-q">{question}</h2><p><b>现场</b>　{scene}</p><p>{lesson}</p>
<details class="observe" data-ref="{ref}"><summary>看图试一试 · {look}</summary><div></div>
<details><summary>看完再揭晓</summary><p>{answer}</p><a href="#{ref}">读插图原文 →</a></details></details>
<div class="judgment"><small>交付判断 · 选一项，可重试</small><p><b>{prompt}</b></p>{buttons}<p role="status" aria-live="polite"></p></div>
<details><summary>看返工示例，复制任务单（含编程 Agent 工程护栏）</summary>
<blockquote id="brief">输入与边界　[贴上你的文件或截图，例如 box.glb / game.html，或填写项目目录]。动手前先保留可回退的旧版本，用 Git 时先记录提交点，没用 Git 时先复制一份旧文件夹备份。本轮只改下面提到的最小范围。<br>目标　{task}<br>复查　{reply}<br>验收　{review}<br>执行要求　先说明你当前能直接做哪些步骤、不能做哪些步骤。无法操作软件或真机时，请列出最简手动步骤或可运行预览。最后把已实测、推测和待我复核分开列出。</blockquote>
<button id="copy-task" type="button">复制通用人话版任务单</button> <small id="copy-status" role="status"></small>
<details class="code-fold"><summary>给编程型 AI（Cursor / Claude Code / Codex）追加的工程与自动体检护栏</summary>
<blockquote class="eng-brief">{eng_block}</blockquote>
<button class="copy-eng" type="button">复制完整工程版（人话单 + 护栏）</button> <small id="copy-eng-status" role="status"></small></details>
<small>提示：发给 AI 前，把开头 [ ] 里的字换成你的文件名或删掉并附图。若项目已配置 AGENTS.md / CLAUDE.md（见《第一局》8 条铁律），日常只需复制「目标 / 复查 / 验收」三行。</small></details>
{viewer_tip}<details class="bridge"><summary>换成月亮礼盒：如何验「{html.escape(route[no])}」？</summary>
<p>{bridge}</p><a href="{prefix}first-game.html#checks">回到整关验收 →</a></details>
{finale}<p class="go-on">{onward}</p>
<b>学习记录</b><p id="progress-copy"></p><progress id="progress-bar" aria-label="全册已读进度"></progress>
<div id="retry"></div><p><a id="resume-here" href="#{basic[0]}">读本册核心图文</a><a id="guided"></a></p>
<small>小课按交付判断单独计分。按主题路线走请点上方「下一课」，页顶的「上一册」「下一册」按全书编号翻页。想追问背后原理？下方标「核心」的几节是精选图文（偶有括号里的程序或公式细节，看不懂直接跳过也不影响理解），其余公式与计算题均可选读。</small>
<div class="related">相关章节　{toc}</div></div>"""
    s=s.replace('</h1>','</h1>'+wrap(guide),1)
    s=s.replace("widget.querySelector('[role=status]').textContent=(j===k?", "key.dataset.right=j===k?'1':'0';widget.querySelector('[role=status]').textContent=(j===k?")
    s=s.replace("key.dataset.right=j===k?'1':'0';"*2, "key.dataset.right=j===k?'1':'0';")
    assert s.count('key.dataset.right=')==1
    s=s.replace('练习结果只保留在当前页面。','提交记录保存在当前浏览器，最近一次提交计分，可在总目录导出备份。')
    pages.append((target,s))
for n,(path,s) in enumerate(pages,1):
    path.write_text(render(s,n,catalog))

home=re.sub(r'<script>document.querySelector\(\'input\'\).oninput=.*?</script>','',home,flags=re.S)
home=home.replace('<input type="search"', '<input id="find" type="search"')
home=home.replace('练习结果只保留在当前页面。','')
home=re.sub(r'<header[^>]*>.*?</header>', '''<header id="top" class="book-cover"><a class="jacket" href="assets/cover.png"><img width="1024" height="1536" src="assets/cover.png" alt="打开高清封面。机器人从线框平台跃向藏有月亮宝箱的浮岛"></a><div><strong>AI × 3D　/　全 25 册</strong><h1>看懂 3D，带 AI 做游戏</h1><p>一本面向 AI 时代游戏创作者的三维知识图解手册。</p><a href="preface.html">读前言 →</a><a href="credits.html">授权与署名</a></div></header>''',home,count=1,flags=re.S)
hub="""<nav class="shortcuts" aria-label="快速阅读"><a href="preface.html">前言</a><a href="start.html">纸盒开篇</a><a href="first-game.html">第一局</a><a href="#study">学习记录</a><a href="#find">查找章节</a><a href="https://github.com/odinxu/3d-with-ai/releases/download/v1.1.0/3d-with-ai-1.1.0.zip">离线下载</a><a href="https://github.com/odinxu/3d-with-ai">GitHub</a></nav><div class="intro-link"><a href="start.html">第一次接触 3D？从折纸盒开始 →</a><p>试着把六张平面图折成立方体，再点三角形内部，看看颜色是从图片哪里取来的。</p><p><a href="first-game.html">实战篇 · 做出第一局能玩的游戏 →</a>　<a href="preface.html" style="font-size:15px">先看 1 分钟 AI 分工</a></p><p>先试玩两个版本，找出重复发奖的原因，再选一条路线。零基础按「纸盒开篇 → 第一局 → 25 册顶部无公式小课」即可走完全程。想做第一款小游戏，推荐先走「初次交付」5 课（约 40 分钟）。产品经理与独立开发者推荐优先连刷「初次交付 + 上线与复测」11 课。正文公式、代码和 250 道参数估算题均为进阶可选。下面的案例均为教学情境。</p><div class="paths">"""+paths()+"""</div><a id="continue-track"></a></div>
<div id="save-warning" hidden></div><div class="hub" id="study"><h2>我的学习记录</h2><a id="lab-summary" href="first-game.html#checks"></a><p id="overall"></p><a id="resume">继续阅读</a>
<details id="review-list"><summary id="wrongcount">待复习错题</summary><p>点击题目回到原处。重做正确后会从这里移除，历次提交仍在下方保留。</p><div id="mistakes"></div></details>
<details><summary id="historycount">全部答题记录</summary><div id="attempts"></div></details>
<details><summary>本地保存与备份</summary><p>按节末标记统计阅读进度。每册 1 道交付判断独立计分，另有 5 道预测题和 5 道计算题。正确率按每题最后一次提交计算，未作答不计入分母。开篇供体验。实战篇另计，草稿和勾选按最近保存的整份记录恢复，历次裁决合并。</p>
<p>学习数据保存在当前浏览器，本站不会上传。未加密的 JSON 备份含答题历史和实战草稿，请妥善保管。隐私窗口、清除站点数据或换浏览器可能导致记录丢失。直接打开文件时，部分浏览器会隔离各页存储。若目录与单册不同步，请通过固定地址的本地静态站点阅读。迁移前请先备份。</p>
<button id="export" type="button">导出 JSON 备份（存成一个小文件）</button><label>合并备份<input type="file" id="import" accept="application/json,.json"></label><small id="transfer" role="status"></small></details></div>"""
home=home.replace('</header>','</header>'+wrap(hub),1)
# 从每一册现有正文生成搜索内容，避免旧图注继续出现在索引里。
def search_text(s):
    article=strip(s).split('<article>',1)[1].split('</article>',1)[0]
    article=re.sub(r'<script.*?</script>','',article,flags=re.S)
    return html.escape(' '.join(html.unescape(re.sub('<[^>]+>',' ',article)).split()))
texts=iter(search_text(s) for _,s in pages)
home=re.sub(r'data-key="[^"]*"',lambda m:'data-key="'+next(texts)+'"',home)
index.write_text(render(home,0,catalog))

# 图像清单同时用于核对来源和发现意外替换。
from hashlib import sha256
from 技术插图 import plates
rows = ['文件\t来源\tSHA-256\t图像说明']
def record(path, origin, alt):
    digest = sha256(path.read_bytes()).hexdigest()
    rows.append('\t'.join([path.relative_to(root.parent).as_posix(),origin,digest,' '.join(html.unescape(alt).split())]))

record(folder/'assets/cover.png','AI 生成封面','机器人从线框平台跃向月亮宝箱')
record(folder/'assets/social-preview.jpg','AI 生成并经 Codex image_gen 重绘，经视觉复核','机器人跃向月亮宝箱。看懂 3D，带 AI 做游戏，25 册 · 163 个交互实验')
codex_regen = {(1, 8), (2, 4), (6, 3), (9, 1), (9, 3), (12, 1), (16, 1), (25, 1)}
for n,(file,page) in enumerate(pages,1):
    for i,tag in enumerate(re.findall(r'<img [^>]*src="../assets/images/[^>]*>',page),1):
        path = (file.parent/re.search(r'src="([^"]+)"',tag)[1]).resolve()
        origin = '历史矢量图' if path.suffix=='.svg' else '历史位图，生成信息不完整'
        if (n,i) in plates:
            origin = 'tools/技术插图.py'
        elif (n,i)==(8,3):
            origin = 'tools/生成校准球.py'
        elif (n,i) in codex_regen:
            origin = 'Codex image_gen 重绘，经视觉复核'
        record(path,origin,re.search(r'alt="([^"]+)"',tag)[1])
(root.parent/'editorial/images.tsv').write_text('\n'.join(rows)+'\n', encoding='utf-8')
