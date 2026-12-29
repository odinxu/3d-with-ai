# SPDX-License-Identifier: MIT
"""在独立离线 Chrome 会话中复算固定题，核对预测题和实验端点。需要 Python Playwright 与 Chrome。"""
import re
from math import atan, cos, degrees, log10, pi, sqrt, tan
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent/'docs'
files = re.findall('<a href="([^"]+)" data-key=', (root/'index.html').read_text())
# 依据题意单独计算，禁止从网页显示的答案回填。
answers = [
 [384,40,.3,480,1400],
 [45,25,-4,400,-8],
 [45,-16,12.5,45,25],
 [1000/60-18,225,5,510,4.6656],
 [9,2704,21.25,5,188],
 [1,-3,2,1.5,.5],
 [120*sqrt(3),2*degrees(atan(.6*tan(35*pi/180))),-.8,.5,3600000*(2-1/200)/65535],
 [1,.25,100*48/2048,1.1,2/3],
 [10,3,12,1.8,9],
 [96,3,9,20,1.769472],
 [1.5,73.728,degrees(atan(.5)),72*pi,66],
 [2,13,12,3,9100],
 [6,6,11,60,168.75],
 [4,4,20,100/3,25],
 [3.6,-5,600/pi,-1.2,96],
 [60*(1-cos(pi/12)),240,288,5.12,.75],
 [2,450,15.625,1.3,-9],
 [.75,20,84.375,.125,192],
 [200,50,50,12.5,2.985984],
 [720,4,12,48,7500],
 [1500,606,4,50,50],
 [200,-20*log10(4),50*sqrt(2),108,8640000/1048576],
 [900,6.4,80,3,59.049],
 [25,.036,35,5,196*sqrt((.21+.2211)/4000)],
 [40,37.5,9000,315,20]
]
assert len(files)==len(answers)==25
check = """expected => {
 const read=(p,s)=>[...p.querySelectorAll(s)], problems=[];
 const labs=read(document,'.study'),pred=read(document,'.predict'),quiz=read(document,'.solve');
 if([labs,pred,quiz].some(a=>a.length!==5))throw Error('题数异常');
 const verify=(ok,i,t)=>{if(!ok)problems.push((i+1)+' '+t)};
 labs.forEach((lab,i)=>{
  let [x,y]=read(lab,'input'),[reset,save,extreme]=read(lab,'button');
  let result=()=>Number(lab.querySelector('tbody tr:last-child td:last-child').textContent);
  for(let a of [x.min,x.max])for(let b of [y.min,y.max]){
   x.value=a;y.value=b;x.dispatchEvent(new Event('input',{bubbles:true}));
   verify(Number.isFinite(result())&&!/NaN|Infinity/.test(decodeURIComponent(lab.querySelector('img').src)),i,'端点非有限值');
  }
  reset.click();let start=result(),correct=0;
  for(let [k,btn] of read(pred[i],'button').entries()){
   btn.click();let end=result(),answer=end>start?0:end<start?1:2;
   verify((btn.dataset.right==='1')===(answer===k),i,'预测与前后读数不一致');correct+=+(btn.dataset.right==='1');
  }
  verify(correct===1,i,'预测正确项数量不为一');
  const el=quiz[i],[submit,load]=read(el,'button'),input=el.querySelector('input');
  load.click();
  verify([+x.value,+y.value].join(',')===el.dataset.values,i,'题目输入被滑块改写');
  verify(Math.abs(result()-expected[i])<.000051,i,'参考 '+expected[i]+' 网页 '+result());
  input.value=expected[i]+Math.max(1,Math.abs(expected[i]));submit.click();
  verify(el.dataset.correct==='0',i,'明显错误被接受');
  input.value=expected[i];submit.click();
  verify(el.dataset.correct==='1',i,'正确答案未获分');
 });
 return problems;
}"""
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome')
    page=browser.new_page(offline=True)
    errors=[]
    page.on('pageerror', lambda e: errors.append(str(e)))
    for n,(f,expected) in enumerate(zip(files,answers),1):
        page.goto((root/f).resolve().as_uri())
        for item in page.evaluate(check,expected):
            errors.append(f'{n:02} 册 {item}')
    def demo(vol,idx,values,expected):
        page.goto((root/files[vol-1]).resolve().as_uri())
        result=page.locator('.demo').nth(idx).evaluate("""(el,values)=>{
          el.querySelectorAll('input').forEach((f,i)=>f.value=values[i]);
          el.dispatchEvent(new Event('input',{bubbles:true}));
          return el.querySelector('p').innerText
        }""",values)
        assert expected in result,(vol,values,result)
    demo(6,2,[90,90,0],'90.00°')
    assert page.locator('.demo canvas').nth(2).evaluate("""c=>c.getContext('2d').getImageData(170,276,1,1).data[0]===194""")
    demo(7,1,[25,1,7,7,8],'超出垂直')
    demo(9,1,[25,0,500],'无命中')
    demo(15,0,[30,30,188],'359')
    demo(18,0,[0,25,0],'0 个属于亮边')
    assert page.locator('.demo canvas').evaluate("""c=>{
        const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
        for(let i=0;i<d.length;i+=4)if(d[i]===194&&d[i+1]===83&&d[i+2]===28)return false;
        return true
    }""")
    demo(18,0,[100,25,0],'保留 0.00%')
    demo(19,0,[1,1,1,0],'蓝被挡')
    demo(20,0,[2,1,8,0,1],'共同')
    demo(21,0,[320,820,45,60,1],'已重叠')
    demo(23,0,[3,3,9,0],'没有可行')
    # 同一落点在快慢两种刷新节奏下，都不能被后一帧的位置改变。
    page.add_init_script("""window.requestAnimationFrame=fn=>(window.step=fn,1);
        window.cancelAnimationFrame=()=>{window.step=null};performance.now=()=>window.ms||0;""")
    page.goto((root/'first-game.html').as_uri())
    for interval in [10,60]:
        for start,expected in [(303,'落水'),(306,'到达'),(364,'到达')]:
            log=page.evaluate("""([x,dt])=>{
              const click=id=>document.getElementById(id).click()
              window.ms=0;click('restart');click('action')
              function advance(end){while(window.ms<end&&window.step){
                window.ms=Math.min(end,window.ms+dt);const fn=window.step;window.step=null;fn(window.ms)
              }}
              advance((x-88)/.16);click('action');advance(6000);
              return document.getElementById('log').textContent
            }""",[start,interval])
            assert expected in log,(interval,start,log)
    browser.close()
    assert not errors,errors
    print("25 册通过。复算 125 道计算题，核对 375 次预测选择与 500 组参数端点。")
