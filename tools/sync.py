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
 ('角色与美术', {16:'武器轮廓',2:'袖子拉丝',17:'脚底打滑',3:'整排发亮',18:'护盾残影',19:'玻璃穿插'}),
 ('玩法与操作', {6:'车灯转向',9:'卡在门口',12:'人群堵塞',11:'路标难找',21:'双指冲突',10:'打空误报',22:'声音方向',23:'断桥太难'}),
 ('上线与复测', {15:'换壳手感',4:'森林卡顿',5:'切关退出',20:'首屏点不动',13:'重复发奖',24:'广告效果'})]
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
    guide=f"""<div id="save-warning" hidden></div>
<div class="book-progress" id="ai-task">
<small>无公式小课　/　{name}　{step} / {len(route)}　 ·　<a href="{prefix}index.html">换路线</a></small>
<h2 class="task-q">{question}</h2><p><b>现场</b>　{scene}</p><p>{lesson}</p>
<details class="observe" data-ref="{ref}"><summary>看图试一试 · {look}</summary><div></div>
<details><summary>看完再揭晓</summary><p>{answer}</p><a href="#{ref}">读插图原文 →</a></details></details>
<div class="judgment"><small>交付判断 · 选一项，可重试</small><p><b>{prompt}</b></p>{buttons}<p role="status" aria-live="polite"></p></div>
<details><summary>看返工示例，复制完整任务单</summary>
<blockquote id="brief">目标　{task}<br>复查　{reply}<br>验收　{review}<br>请先确认可用工具与输入文件。把实测结果、推断和待验证事项分开列出。</blockquote>
<button id="copy-task" type="button">复制任务单</button> <small id="copy-status" role="status"></small></details>
<details class="bridge"><summary>换成月亮礼盒这一关，你会怎么验？</summary>
<p>{bridge}</p><a href="{prefix}first-game.html#checks">回到整关验收 →</a></details>
{finale}<p class="go-on">{onward}<a href="{prefix}start.html">回到纸盒实验</a></p>
<b>学习记录</b><p id="progress-copy"></p><progress id="progress-bar" aria-label="全册已读进度"></progress>
<div id="retry"></div><p><a id="resume-here" href="#{basic[0]}">选读正文</a><a id="guided"></a></p>
<small>小课按交付判断单独计分。以下正文、软件步骤和计算题都可选读。节末可标记已读。</small>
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
hub="""<nav class="shortcuts" aria-label="快速阅读"><a href="preface.html">前言</a><a href="start.html">纸盒开篇</a><a href="first-game.html">第一局</a><a href="#study">学习记录</a><a href="#find">查找章节</a><a href="https://github.com/odinxu/3d-with-ai/releases/download/v1.0.0/3d-with-ai-1.0.0.zip">离线下载</a><a href="https://github.com/odinxu/3d-with-ai">GitHub</a></nav><div class="intro-link"><a href="start.html">第一次接触 3D？从折纸盒开始 →</a><p>试着把六张平面图折成立方体，再点三角形内部，看看颜色是从图片哪里取来的。</p><p><a href="first-game.html">实战篇 · 做出第一局能玩的游戏 →</a></p><p>先试玩两个版本，找出重复发奖的原因，再选一条路线。每课先看现场，选一次处理办法，再展开返工示例。零基础按「纸盒开篇 → 第一局 → 25 册顶部无公式小课」即可走完全程；正文里的公式、代码和 250 道技术题均为进阶选读，可按需跳过。跨主题选课前若尚未了解网格与 UV，建议先看第 01 册。下面的案例均为教学情境。</p><div class="paths">"""+paths()+"""</div><a id="continue-track"></a></div>
<div id="save-warning" hidden></div><div class="hub" id="study"><h2>我的学习记录</h2><a id="lab-summary" href="first-game.html#checks"></a><p id="overall"></p><a id="resume">继续阅读</a>
<details id="review-list"><summary id="wrongcount">待复习错题</summary><p>点击题目回到原处。重做正确后会从这里移除，历次提交仍在下方保留。</p><div id="mistakes"></div></details>
<details><summary id="historycount">全部答题记录</summary><div id="attempts"></div></details>
<details><summary>本地保存与备份</summary><p>按节末标记统计阅读进度。每册 1 道交付判断独立计分，另有 5 道预测题和 5 道计算题。正确率按每题最后一次提交计算，未作答不计入分母。开篇供体验。实战篇另计，草稿和勾选按最近保存的整份记录恢复，历次裁决合并。</p>
<p>学习数据保存在当前浏览器，本站不会上传。未加密的 JSON 备份含答题历史和实战草稿，请妥善保管。隐私窗口、清除站点数据或换浏览器可能导致记录丢失。直接打开文件时，部分浏览器会隔离各页存储。若目录与单册不同步，请通过固定地址的本地静态站点阅读。迁移前请先备份。</p>
<button id="export" type="button">导出 JSON 备份</button><label>合并备份<input type="file" id="import" accept="application/json,.json"></label><small id="transfer" role="status"></small></details></div>"""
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
codex_regen = {(1, 8), (2, 4), (6, 3), (9, 1), (9, 3), (12, 1), (25, 1)}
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
