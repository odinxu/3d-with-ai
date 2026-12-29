# SPDX-License-Identifier: MIT
"""手册技术图。以正文静态插图次序编号，排除运行时绘制的曲线。"""
import math, re, html
from pathlib import Path
from xml.etree import ElementTree

ink,teal,blue,red,amber,light,white='#20374b','#087660','#245db0','#c44732','#f0a936','#dcece7','#fffefa'
def text(x,y,t,c=ink,size=20):
    return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{c}" font-size="{size}" font-weight="600">{html.escape(str(t))}</text>'
def box(x,y,w,h,c,stroke='none',r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{stroke}" rx="{r}"/>'
def dot(x,y,r,c,stroke='none'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}"/>'
def line(x,y,u,v,c=ink,w=3):
    return f'<path d="M{x},{y}L{u},{v}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def poly(points,c,stroke=ink):
    return f'<polygon points="{points}" fill="{c}" stroke="{stroke}" stroke-width="2"/>'
def at(x,y,s,k=1,angle=0):
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({k})">{s}</g>'
def arrow(x,y,u,v,c):
    return line(x,y,u,v,c,4)+at(u,v,poly('0,0 -12,-6 -12,6',c,c),1,math.degrees(math.atan2(v-y,u-x)))
def row(labels):
    return ''.join(text(800*(i+.5)/len(labels),50,t) for i,t in enumerate(labels))
plates={}
alts={}
def put(n,i,caption,art,alt=None):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="552" viewBox="0 0 800 368" font-family="system-ui,sans-serif">{box(0,0,800,368,white)}{art}</svg>'
    ElementTree.fromstring(svg)
    plates[n,i]=(caption,svg)
    if alt:alts[n,i]=alt

# 同一锁扣几何投到四个通道
s=row(['基础色','金属度','粗糙度','环境遮蔽 AO'])
for i,(wood,iron,brass) in enumerate([('#ad6336','#7f898a','#ecb44a'),('#000','#fff','#fff'),('#ccc','#888','#444'),('#fff','#fff','#fff')]):
    a=box(0,0,172,174,wood,ink)
    for x in [12,136]:
        if i==3:a+=box(x-6,1,36,172,'#aaa')
        a+=box(x,1,24,172,iron)
        for y in (20,154):
            if i==3:a+=dot(x+12,y,10,'#aaa')
            a+=dot(x+12,y,7,brass)
    if i==3:a+=box(51,38,70,98,'#999',r=10)
    a+=box(57,44,58,86,brass,r=7)
    s+=at(14+i*200,92,a)+text(100+200*i,310,['黄铜锁扣','金属为白','锁扣更光滑','缝隙较暗'][i])
put(1,5,'同一木板、铁条、黄铜铆钉与锁扣。基础色未画高光。裸金属在金属度图里为白，非金属为纯黑 0，AO 只示意接触处的遮蔽。',s,'木箱锁扣在基础色、金属度、粗糙度和环境遮蔽四个贴图通道下的并排对照')
rim=' '.join(f'{99*math.cos(i*math.pi/6):.2f},{99*math.sin(i*math.pi/6):.2f}' for i in range(12))
def ridge_shade(dot_val):
    t=max(0,min(1,0.5+0.5*dot_val))
    return f'rgb({round(117+(255-117)*t)},{round(67+(207-67)*t)},{round(35+(142-35)*t)})'
s=row(['高模 · 浮雕','低模 · 平面','同一低模 · 模拟明暗'])
for i,x in enumerate([135,400,665]):
    a=dot(0,0,99,'#bc8456',ink) if not i else poly(rim,'#bc8456')
    if i!=1:
        for d in range(0,360,45):
            rad=math.radians(d-90)
            tx,ty=math.cos(rad),math.sin(rad)
            nx,ny=-ty,tx
            c1=ridge_shade(nx*-0.7071+ny*-0.7071)
            c2=ridge_shade(-nx*-0.7071-ny*-0.7071)
            x0,y0,x1,y1=33*tx,33*ty,73*tx,73*ty
            a+=line(x0-2.8*nx,y0-2.8*ny,x1-2.8*nx,y1-2.8*ny,c1,5.5)
            a+=line(x0+2.8*nx,y0+2.8*ny,x1+2.8*nx,y1+2.8*ny,c2,5.5)
    s+=at(x,185,a+dot(0,0,21,amber,ink))
put(1,6,'比较中、右两块盾牌。两者外圈是完全相同的十二边形。右图以统一左上方来光的亮暗模拟凸纹，不能把边缘变圆。',s+text(400,333,'对照外缘的折角，法线贴图只改变着色',teal),'圆形高模盾牌、十二边形平面低模与模拟浮雕明暗的十二边形低模对比')
s=row(['伸直','只绕肘关节转 90°'])
for x in [60,460]:
    y=240;u=x+150
    a,b=(u+130,y) if x==60 else (u,y-130)
    s+=line(x,y,u,y,teal,20)+line(u,y,a,b,amber,20)
    for xx,yy,t in [(x,y,'肩'),(u,y,'肘'),(a,b,'腕')]:
        s+=dot(xx,yy,8,ink)+text(xx-30 if t=='肘' and x==460 else xx,yy-24,t)
    s+=text(u,302,'上臂 150　前臂 130',teal)
s+='<path d="M740 240 A130 130 0 0 0 610 110" fill="none" stroke="#c44732" stroke-dasharray="6 5" stroke-width="3"/>'
put(2,3,'两图肩、肘的位置和两段骨长都不变。右图虚线是手腕绕肘转动的路径，长度以图内单位表示。',s,'手臂伸直与仅绕肘关节旋转 90° 的骨骼位置对比')
def person(hip,feet,swing):
    x,y=hip
    a=line(x,y,x,122,ink,11)+dot(x,96,19,ink)
    for i,(u,v) in enumerate(feet):
        c=[blue,red][i]
        dash=' stroke-dasharray="7 4"' if i==1 else ''
        dx,dy=u-x,v-y
        h=math.sqrt(max(0,54**2/(dx**2+dy**2)-.25))
        m,n=(x+u)/2+h*dy,(y+v)/2-h*dx
        a+=f'<path d="M{x},{y}L{m},{n}L{u},{v}L{u+15},{v}" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
        a+=f'<path d="M{x},126L{x+(-1)**i*swing},182" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"{dash}/>'
        a+=text(u+7,v+22,'LR'[i],c,13)
    return a
s=row(['左脚在前','右脚经过','右脚在前','左脚经过'])
for i in range(4):
    feet=[(140,285),(60,285)] if i%2==0 else [(100,285),(85,263)]
    s+=at(200*i,0,line(15,290,185,290)+person((100,187 if i%2==0 else 179),feet[::-1] if i>=2 else feet,[-42,3,42,-3][i]))
put(2,6,'向右行走，蓝实线为左侧肢体，红虚线为右侧。左脚向前落地时右臂在前。四幅是不同相位，未按等时间采样。',s+text(400,339,'蓝 · 左臂与左腿（L）　　　红 · 右臂与右腿（R）'),'四幅步态剪影展示左右手脚的对侧摆动')
s=row(['未选中','选中乙','取消选择'])
for j in range(3):
    for k in range(3):
        x=37+265*j+k*72
        c=teal if j==k==1 else '#905631'
        s+=box(x,128,62,74,c,ink,6)+box(x,146,62,6,amber)+box(x+26,143,10,18,ink)+text(x+31,241,'甲乙丙'[k])
        if j==k==1:s+=f'<rect x="{x-4}" y="124" width="70" height="82" fill="none" stroke="{teal}" stroke-width="4" stroke-dasharray="6 4" rx="8"/>'+text(x+31,114,'★ 已选中',teal,15)
put(3,8,'三个时刻的同一组箱子。只在中间一帧改变乙的颜色并加虚线框与标记。染色、描边和向外扩散的光晕是三个可分别检查的效果。',s+text(400,315,'对比甲与丙，确认未选中的外观没有变化。',teal),'甲乙丙三只箱子在未选中、选中乙与取消选择三个时刻的状态对比')

s=''
for j,k in enumerate([1,.5,.25,.125]):
    x=[32,385,595,728][j]
    a=box(0,0,248,248,'#65c5d1')+dot(124,136,90,'#ffdf94')+dot(124,136,74,teal)+box(110,66,32,133,white)+box(110,102,32,29,red)+poly('98,66 154,66 126,38',red,red)
    s+=at(x,185-124*k,a,k)+text(x+124*k,342,int(1024*k))
put(5,3,'同一张正方形岛屿图，标注每层边长（像素）。长宽各减半，面积变成四分之一。这里只演示比例，未模拟下采样滤波。',s,'边长 1024、512、256、128 像素的四级 Mipmap 尺寸对比')
# 正交相机沿 -Z 看平面与斜板
for n,i in [(5,6),(19,1)]:
    s=row(['同一机位 · 颜色','深度 · 近白远黑','亮区提取' if n==5 else '观察空间法线'])
    for j in range(3):
        a=box(0,0,220,192,['#567792','#222','#000' if n==5 else '#8080ff'][j])
        for u in range(126):
            g=96+u
            a+=box(25+u,66,1.1,105,['#cb7245',f'rgb({g},{g},{g})','#000' if n==5 else '#2580da'][j])
        a+=box(123,31,74,96,[amber,white,'#fff' if n==5 else '#8080ff'][j])
        s+=at(24+j*266,86,a)
    put(n,i,'相同像素对应相同表面。黄色面板最近，橙色斜板右侧更近，背景最远。'+('右图只提取黄色面板，尚未模糊。（中图用近白远黑便于肉眼分辨远近，不同图形后端的真实深度数值约定详见第 19 册。）' if n==5 else '右图把朝向编码为颜色，斜板朝左，面板和背景都正对镜头。深度仅示意远近次序。'),s+text(400,330,'对照斜板右上角被面板挡住的区域。'),'同一机位下颜色、深度与'+('亮区提取' if n==5 else '观察空间法线')+'三个缓冲画面并排')

s=row(['初始 · 车头朝 −Z','左转 90° · 车头朝 −X'])
for i,x in enumerate([200,600]):
    a=box(-55,-80,110,160,light,teal,12)+poly('-25,-53 25,-53 0,-75',teal,teal)+dot(56,0,12,amber,ink)
    s+=at(x,194,a,1,-90*i)+dot(x,194,6,ink)+arrow(x-151,111,x-89,111,red)+arrow(x-151,111,x-151,177,blue)+text(x-82,99,'+X',red)+text(x-150,205,'+Z',blue)
put(6,1,'从上往下看，世界 +X 向右，+Z 向纸下，+Y 朝读者。绿三角标出车头，黄灯始终装在车身右侧。绕 +Y 转正 90° 是左转。',s+text(400,331,'世界轴固定，右侧灯从车身右方转到纸面上方。',teal),'俯视车辆原地左转 90° 前后世界坐标轴与车灯位置对比')
s=poly('80,180 725,25.25 725,334.75','#fff1c9',amber)+box(50,155,44,50,teal)+dot(80,180,9,amber)
for x,y,t in [(340,195,'无遮挡'),(618,90,'墙后'),(600,305,'边缘')]:
    s+=line(80,180,x,y,ink,2)+box(x-24,y-24,48,48,'#b87e43',ink)+dot(x,y,5,white)+text(x+69,y+6,t)
s+=box(443,66,18,87,ink)+text(452,48,'墙')
put(6,4,'黄色仅画角度范围，未扣遮挡。上方连线穿墙，中间畅通。下方箱子中心刚好在边界上，需先约定边界算不算命中。',s,'黄色扇形视野内无遮挡、墙后遮挡与压在边界上三个箱子的俯视示意')
s=row(['透视 · 远处更小','正交 · 不随深度缩小'])
for i in range(2):
    for x,y,d in [(-1,1,1),(0,0,1.5),(1,-1,2)]:
        k=1/d if not i else 1
        a=box(-42,-45,84,90,'#b57841',ink,14)+box(-42,-25,84,9,ink)+box(-42,17,84,9,ink)
        s+=at(200+400*i+110*x*k,189+65*y*k,a,k)
    s+=text(200+400*i,342,'左下近　→　右上远',teal)
put(7,1,'同机位、同朝向的三只等大木桶，前向深度依次为 1、1.5、2。两图只换投影方式，最近的桶保持相同画面高度。',s,'透视投影与正交投影下三只等大木桶的成像大小对比')
s=poly('70,180 727,32 727,328','#d8eafa',blue)+dot(70,180,9,ink)+text(75,218,'视点')
for d in [1,2,3]:
    x=70+d*200
    s+=box(x-24,156,48,48,amber,ink)+text(x,244,['近','中','远'][d-1])
put(7,3,'侧看拍摄现场，三个箱子实际一样大。蓝色视野向远方展开，等高的箱子在远处只占画面高度的一小部分。',s,'侧视视锥体中近中远三个等高箱子的投影范围示意')
s=row(['鞋底真有缝','脚已贴地，影子偏移','脚和影子接上'])
for j,x in enumerate([100,365,630]):
    y=214 if j==0 else 252
    s+=box(x-78,252,225,18,light)+box(x+(-23 if j!=1 else 71),252,97,10,ink)+box(x-22,y-110,42,92,teal)+box(x-25,y-30,78,30,'#ac6336',ink,5)
    if j==0:s+=line(x+65,214,x+65,252,red,4)
put(8,1,'侧视排查。先比鞋底和地面的高度，再比投影与鞋底的间距。图中深色条仅代表接触附近的阴影。',s+text(400,325,'固定相机与灯位，先排除站位问题。',teal),'鞋底离地、贴地但阴影偏移与脚影对齐三种情况的侧视图')
s=''
for i,y in enumerate([99,254]):
    s+=text(400,y-59,['只查两端','扫掠范围与首次接触'][i])+line(96,y,704,y,light,60 if i else 3)+box(400,y-50,22,100,ink)+dot(96,y,30,teal)+dot(704,y,30,blue)
    if i:s+=dot(370,y,30,amber)+dot(370,y,4,ink)+text(334,331,'球心到墙面还有一个半径')
put(9,2,'上下两排是同一堵连续的墙。下排浅绿色为假想整段扫掠范围。橙球刚接触左墙面，实际运动可以在此停止。',s,'仅检查起终点穿墙与连续扫掠检测停在墙面的对比')
s=line(30,311,770,311)+text(400,39,'等时间采样 · 同一颗球 · 每次竖直反弹速度保留 2/3')
def bounce(t):
    if t<=1:return 1-t*t
    t-=1
    for k in range(1,20):
        e=(2/3)**k
        if t<=2*e:return t*(2*e-t)
        t-=2*e
    return 0
for j in range(48):
    t=j/12
    s+=dot(44+181*t,301-bounce(t)*211,10,amber,ink)
put(9,4,'正交侧视，球半径和水平速度固定。相邻球影间隔相同时间，采样未必正好落在接触瞬间。首次反弹高度约为初始下落高度的 4/9。',s,'小球以恢复系数 2/3 连续弹跳的等时间采样轨迹图')
s=''
zh_cb={'onLoad':'初次加载','onEnable':'每次启用','start':'首帧前','update':'每帧更新','lateUpdate':'帧末更新','onDisable':'停用退订','onDestroy':'彻底销毁'}
for j,(t,events) in enumerate([('首次启用',['onLoad','onEnable','start','update','lateUpdate']),('停用',['onDisable']),('重新启用',['onEnable','update','lateUpdate']),('停用后销毁',['onDisable','onDestroy'])]):
    y=60+j*82
    s+=text(76,y+5,t,ink,19)
    for k,v in enumerate(events):
        x=150+128*k
        s+=box(x,y-27,119,54,teal if j%2==0 else ink,r=7)+text(x+59.5,y-3,v,white,16)+text(x+59.5,y+17,zh_cb[v],'#e5f4ef',13)
put(13,2,'按行从左往右读，省略重复帧。末行从启用状态开始，先停用、再销毁。已经停用的对象不会因销毁再停用一次。归池是项目操作。',s,'Cocos 组件首次启用、停用、重新启用及销毁四条生命周期回调顺序图')
s=row(['未换基直接导入','只翻转 Z','绕 Y 转 180°'])
for j,(x,z) in enumerate([(1,1),(1,-1),(-1,-1)]):
    u=126+266*j
    nose=poly(f'{u-16},{190+z*52} {u+16},{190+z*52} {u},{190+z*72}',teal,teal)
    s+=box(u-66,110,132,160,light)+nose+arrow(u-88,190,u+88,190,red)+arrow(u,96,u,283,blue)+text(u+100,176,'+X',red)+text(u+29,292,'+Z',blue)+dot(u+x*43,190+z*55,13,amber,ink)+text(u,337,['(+X, +Z)','(+X, −Z)','(−X, −Z)'][j])
put(15,2,'三栏均画在 Cocos 右手俯视纸面上（+X 朝右，+Z 朝下），绿三角标车头，黄点标前灯。原 Unity 左手系中车头朝 +Z、黄点为右前灯 (+X, +Z)；中图翻 Z 后车头朝 −Z 且黄点仍在右前 (+X, −Z)，右图绕 Y 转 180° 后黄点跑到左前 (−X, −Z) 造成左右镜像。',s,'Cocos 右手俯视纸面中未换基、只翻转 Z 轴与绕 Y 轴旋转 180° 的车头与前灯对照')
s=row(['斧身正面与柄','对应取图区 · 只展示两块'])
for i in [0,1]:
    for a,b,m,n in [(64+380*i,86,8,4),(124+430*i,166 if not i else 190,2,7)]:
        for x in range(m):
            for y in range(n):
                s+=box(a+x*20,b+y*20,20,20,[light,teal][(x+y)%2],ink)
        s+=text(a+m*20+42,b+n*10+6,f'{m}×{n}')
put(16,4,'把斧身和柄简化成平板，只看两个正面。左边相接，右边分为两块 UV 岛。格数与方向一一对应，背面、厚度条和端盖省略。',s,'斧身 8×4 与斧柄 2×7 方格在模型正面与两块 UV 岛上的对应示意')
s=row(['承重前段','身体前移','承重后段'])
for i in range(3):
    s+=at(266*i,0,line(20,290,240,290)+person((98+i*29,184),[(127,285),(79+47*i,257)],-28+i*28)+line(127,297,127,320,teal,4)+text(127,347,'同一地砖标记',teal))
put(17,3,'三帧取自左脚（L，实线）脚掌平贴地面的短时段，蓝脚与地砖标记保持对齐，右脚（R，虚线）向前摆。自然抬跟时应改看仍着地的脚尖。',s,'三帧侧视行走中支撑脚与地砖标记保持对齐的示意')
s=row(['完整盾面','白留黑去','沿缺口加亮边'])
for j in range(3):
    a=box(-110,-110,220,220,'#141d26') if j==1 else ''
    for y in range(-12,13):
        t=2+round(2*math.sin(y*1.25))
        for x in range(-12,13):
            if x*x+y*y>144:continue
            color=teal if not j else (white if x<=t else '#141d26') if j==1 else (amber if x==t else teal) if x<=t else 'none'
            a+=box(x*8-4,y*8-4,8.1,8.1,color)
    s+=at(135+265*j,187,a)
put(18,3,'格子盾牌使用同一条锯齿边界。中图白色保留、黑色丢弃。右图每行只把紧贴缺口的最后一个保留格涂橙，外圈没有整圈发亮。',s+text(400,337,'对照每一行，右边的缺口和中图黑区一致。',teal),'完整盾牌、黑白消融遮罩与仅沿缺口边界加橙色亮边的像素对照')
s=row(['连续三角形','单点采样 · 每格中心'])
pts=[(1,1),(13,3),(4,11)]
def inside(x,y):
    return all((u-a)*(y-b)>(v-b)*(x-a) for (a,b),(u,v) in zip(pts,pts[1:]+pts[:1]))
for j in [0,1]:
    a=''
    for x in range(14):
        for y in range(12):
            hit=inside(x+.5,y+.5)
            a+=box(x*22,y*22,22,22,amber if j and hit else white,'#bbcfce')
            if j:a+=dot(x*22+11,y*22+11,2,ink)
    a+=poly(' '.join(f'{22*x},{22*y}' for x,y in pts),'none' if j else amber,red)
    s+=at(46+400*j,75,a)
put(19,3,'两边使用同一组三个顶点。右侧格子中心在三角形内才涂满橙色。这个例子没有中心恰在边上的格子，也未开启多重采样。',s,'连续红色三角形与其在像素网格上按格心单点采样的光栅化结果对比')
s=row(['起点与落点都要留余量'])
s+=box(20,260,139,65,teal)+box(659,260,120,65,teal)
for i in range(31):
    t=i/30
    s+=dot(109+600*t,260-500*t*(1-t),7 if i in [0,30] else 4,amber,ink)
put(23,3,'每米画 100 个单位，坑宽 5 米。脚底中心提前半米起跳，飞行 6 米后落在对岸内半米。忽略脚的宽度和停步距离。',s+text(409,306,'坑宽 5 米',ink,24)+text(409,95,'最高点 1.25 米',teal),'提前半米起跳、飞越 5 米坑宽并落入对岸半米内的跳跃抛物线图')

# 砖的底色、切线空间法线、定向光来自同一组四边形
s=row(['基础色','法线 · 绿色向上','左上方来光'])
for j in range(3):
    a=box(0,0,232,196,['#a79e90','#8080ff','#877f73'][j])
    for y in range(4):
        for x in range(2):
            for k,(points,norm) in enumerate([
                ('0,0 110,0 103,7 7,7',(0,.6,.8)),
                ('110,0 110,43 103,36 103,7',(.6,0,.8)),
                ('110,43 0,43 7,36 103,36',(0,-.6,.8)),
                ('0,43 0,0 7,7 7,36',(-.6,0,.8)),
                ('7,7 103,7 103,36 7,36',(0,0,1))]):
                factor=.18+.82*max(0,sum(d*l for d,l in zip(norm,(-.48,.6,.64))))
                rgb=[(192,92,57),tuple(round(127.5*(v+1)) for v in norm),tuple(round(v*factor) for v in (192,92,57))][j]
                c='rgb(%s,%s,%s)'%rgb
                a+=at(3+x*116,3+y*49,f'<polygon points="{points}" fill="{c}" stroke="{c}" stroke-width=".55"/>')
    s+=at(17+266*j,85,a)
put(1,4,'找第一排砖的下边缘。三图砖缝在相同位置。中图平坦区朝外，四边分别倾斜。右图用同一组方向做简化明暗演示，未做色彩管理。',s+text(400,330,'上边与左边朝向光源。下边和右边背离光源。',teal),'砖墙在基础色、OpenGL 切线空间法线与左上定向光着色下的三栏对照')
s=box(34,22,214,322,ink,r=28)+box(43,31,196,304,light,r=19)+box(103,26,76,23,ink,r=10)+box(95,319,92,7,ink,r=3)
s+='<rect x="51" y="58" width="180" height="248" fill="none" stroke="#087660" stroke-width="3"/>'
for x,r in [(97,27),(192,21)]:
    s+=dot(x,257,r,amber if x>100 else teal)+f'<circle cx="{x}" cy="257" r="36" stroke-dasharray="5 4" stroke="{red}" stroke-width="3" fill="none"/>'
for x,y,t,c in [(141,38,'顶部凹口',ink),(231,100,'绿色实线框内安排交互',teal),(228,257,'红色虚线圆是实际响应区',red),(160,322,'底部系统手势区',ink)]:
    s+=line(x,y,363,y,c,2)+text(542,y+7,t,c,23)
s+=dot(97,257,10,white)+text(192,265,'跳',ink)+text(543,161,'摇杆在左，动作键在右')+text(543,195,'点在图标外也可能生效')
put(21,3,'检查顶部凹口和底部手势区。圆形触摸范围比图标略宽，但没有越出可用区域，也不相互重叠。正式交付要索取真实设备叠图。',s,'手机屏幕刘海、底部手势区、安全框与摇杆动作键触摸热区示意图')

s=row(['离墙较远','向墙靠近'])
for j in range(2):
    shoulder=54+75*j
    wrist=315
    elbow=(shoulder+wrist)/2
    y=136+math.sqrt(135**2-(elbow-shoulder)**2)
    a=box(331,72,16,227,ink)+line(shoulder,136,shoulder,284,light,25)
    a+=line(shoulder,136,elbow,y,blue,14)+line(elbow,y,wrist,136,amber,14)
    a+=line(wrist,136,330,136,teal,9)+line(327,118,327,148,teal,8)
    for x,v,label in [(shoulder,136,'肩'),(elbow,y,'肘'),(wrist,136,'腕')]:
        a+=dot(x,v,7,ink)+text(x,v+(32 if label=='肘' else -23),label)
    s+=at(400*j,0,a)
put(2,5,'同一只手，墙和腕部目标不变。肩向右平移，肘向下弯。两帧的上臂与前臂分别保持原长，手掌仍贴墙。',s+text(400,338,'蓝色和橙色骨段各长 135 个图内单位。',teal),'肩部向墙靠近时两段等长手臂弯曲以保持手掌贴墙的 IK 示意')

def redraw(s,n):
    index=0
    def replace(m):
        nonlocal index
        index+=1
        if (n,index) not in plates:return m[0]
        caption,svg=plates[n,index]
        alt=alts.get((n,index),caption)
        path = f'assets/images/{n:02}/{index:02}.svg'
        (Path(__file__).resolve().parent.parent/'docs'/path).write_text(svg)
        label=f'<b>图 {index:02}</b>　'
        return (f'<img class="diagram" width="1200" height="552" role="button" tabindex="0" alt="{html.escape(alt)}" '
                f'src="../{path}"><figcaption>{label}{caption}</figcaption>')
    return re.sub(r'<img [^>]*src="../assets/images/[^>]+>\s*<figcaption>.*?</figcaption>',replace,s,flags=re.S)
