# SPDX-License-Identifier: MIT
"""从第 3 册原始材质球实验重算第 8 册对照图。使用离线 Chrome，运行后再同步学习功能。"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import re, base64

root = Path(__file__).resolve().parent.parent/'docs'
files = re.findall('<a href="([^"]+)" data-key=', (root/'index.html').read_text())
with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome")
    page=browser.new_page(offline=True)
    page.goto((root/files[2]).resolve().as_uri())
    src=page.evaluate("""()=>{
      const lab=document.querySelector('#light'),[color,dir,metal,rough,env]=lab.querySelectorAll('input');
      const canvas=document.createElement('canvas');canvas.width=1200;canvas.height=552;
      const g=canvas.getContext('2d');
      g.fillStyle='#fffefa';g.fillRect(0,0,1200,552);
      g.fillStyle='#20374b';g.textAlign='center';g.font='600 30px system-ui';
      color.value='#b0b0b0';dir.value=-38;env.checked=true;
      for(const [i,m,r] of [[0,0,80],[1,100,20],[2,100,80]]){
        metal.value=m;rough.value=r;lab.dispatchEvent(new Event('input'));
        g.drawImage(lab.querySelector('canvas'),20+400*i,62,360,360);
        g.fillText((m?'金属':'非金属')+' · 粗糙度 '+(r/100).toFixed(1),200+i*400,465);
      }
      return canvas.toDataURL('image/png')
    }""")
    browser.close()
assert src.startswith('data:image/png;base64,')
(root/'assets/images/08/03.png').write_bytes(base64.b64decode(src.split(',')[1]))
src='../assets/images/08/03.png'
p=root/files[7]
s=p.read_text()
start=s.index('<img ',s.index('<section id="ch5">'))
end=s.index('</figcaption>',start)
caption='来自第 3 册材质球实验。三球同底色、同灯位、同环境。比较中球和右球，只调粗糙度。比较左球和右球，只调金属度。这里不模拟落地阴影。'
p.write_text(s[:start]+f'<img role="button" tabindex="0" width="1200" height="552" class="diagram" alt="{caption}" src="{src}"><figcaption>{caption}'+s[end:])
