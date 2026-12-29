# SPDX-License-Identifier: MIT
"""用隔离的浏览器模拟从离线目录迁移到项目子路径。可传入旧版 index.html。"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import json
import sys
from playwright.sync_api import sync_playwright

docs = Path(__file__).resolve().parents[1]/'docs'
source = (Path(sys.argv[1]) if len(sys.argv)>1 else docs/'index.html').resolve().as_uri()


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


with TemporaryDirectory() as tmp, sync_playwright() as pw:
    root = Path(tmp)
    public = root/'site'
    public.mkdir()
    (public/'book').symlink_to(docs, target_is_directory=True)
    browser = pw.chromium.launch(channel='chrome')
    errors = []
    def page(offline):
        q = browser.new_page(offline=offline)
        q.set_default_timeout(6000)
        q.on('pageerror', lambda e: errors.append(str(e)))
        return q

    q = page(True)
    q.goto(source)
    cards = 'main>section>a'
    urls = q.locator(cards).evaluate_all('els=>els.map(e=>e.href)')
    game = q.locator('.intro-link a').nth(1).evaluate('a=>a.href')
    assert len(urls)==25
    for url in urls:
        q.goto(url)
        q.locator('.read-action button').first.evaluate('b=>b.click()')
        q.locator('.judgment button[data-answer="0"]').first.evaluate('b=>b.click()')
    q.goto(game)
    q.fill('#memo','迁移演练')
    q.locator('#list input').first.check()
    q.locator('#answers button').nth(1).click()
    q.goto(source)
    q.locator('.hub details').last.locator('summary').click()
    with q.expect_download() as event:
        q.click('#export')
    backup = root/'test.json'
    event.value.save_as(backup)
    data = json.loads(backup.read_text())
    assert len(data['books'])==25 and all(b['read'] and b['answers'] for b in data['books'])
    assert data['lab']['memo']=='迁移演练'
    q.close()
    with ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(public))) as server:
        Thread(target=server.serve_forever,daemon=True).start()
        home = f'http://127.0.0.1:{server.server_port}/book/'
        q = page(False)
        q.goto(home)
        q.locator('.jacket img').evaluate('img=>img.decode()')
        for w in [320,390,1280]:
            q.set_viewport_size({'width':w,'height':900})
            assert q.evaluate('document.documentElement.scrollWidth')<=w
        for _ in range(2):
            q.reload()
            q.set_input_files('#import',backup)
            q.wait_for_function("document.querySelector('#transfer').textContent.includes('已按时间合并')")
            assert q.inner_text('#wrongcount').endswith('25')
            assert q.inner_text('#historycount').endswith('26')
        q.set_input_files('#import',{'name':'test.json','mimeType':'application/json','buffer':b'{}'})
        q.wait_for_function("document.querySelector('#transfer').textContent.includes('未能导入')")
        q.click('#wrongcount')
        q.locator('#mistakes a').first.click()
        q.locator('.judgment button[data-answer="1"]').click()
        q.goto(home)
        assert q.inner_text('#wrongcount').endswith('24')
        q.fill('#find','不应匹配的搜索词XYZ123')
        assert q.locator(cards+':visible').count()==0
        q.fill('#find','')
        assert q.locator(cards+':visible').count()==25
        for url in q.locator(cards).evaluate_all('els=>els.map(e=>e.href)'):
            q.goto(url)
            assert q.locator('.study').count()==5
            q.evaluate("async()=>Promise.all([...document.querySelectorAll('img[src]')].map(i=>{i.loading='eager';return i.decode().catch(()=>{throw Error(i.src)})}))")
        q.goto(home+'first-game.html')
        assert q.input_value('#memo')=='迁移演练' and q.locator('#list input').first.is_checked()
        q.goto(home+'start.html')
        q.click('#flat')
        assert q.input_value('#fold')=='0'
        q.click('#near')
        q.click('#center')
        # P0-1 回归：答对 1 道计算题后清空输入框再点核对，.grade 不得被误降级。
        q.goto(home+'chapters/01.html')
        q.fill('.solve input >> nth=0', '384')
        q.click('.solve button >> nth=0')
        assert '1 / 5 道正确（按最近提交）' in q.inner_text('.grade')
        q.fill('.solve input >> nth=0', '')
        q.click('.solve button >> nth=0')
        assert '1 / 5 道正确（按最近提交）' in q.inner_text('.grade')
        # P0-2 回归：localStorage 写满/禁用降级到内存后，导入含 lab 的备份仍须可见。
        q_mem = browser.new_page(offline=False)
        q_mem.on('pageerror', lambda e: errors.append(str(e)))
        q_mem.add_init_script("""const origSet=Storage.prototype.setItem;Storage.prototype.setItem=function(){throw new DOMException('QuotaExceeded','QuotaExceededError');};""")
        q_mem.goto(home)
        q_mem.set_input_files('#import', backup)
        q_mem.wait_for_function("document.querySelector('#transfer').textContent.includes('部分内容只能暂存')")
        assert '实战检查 1/5' in q_mem.inner_text('#lab-summary'), q_mem.inner_text('#lab-summary')
        assert '通过' in q_mem.inner_text('#lab-summary'), q_mem.inner_text('#lab-summary')
        q_mem.close()
        # Round-2 P0-4 回归：单册 localStorage 损坏后，合并合法 JSON 备份必须修复并持久化。
        q_fix = browser.new_page(offline=False)
        q_fix.on('pageerror', lambda e: errors.append(str(e)))
        q_fix.goto(home)
        q_fix.evaluate("localStorage.setItem('cocos3d-handbook.v1.1', '{bad json')")
        q_fix.reload()
        q_fix.set_input_files('#import', backup)
        q_fix.wait_for_function("document.querySelector('#transfer').textContent.includes('已按时间合并')")
        q_fix.reload()
        healed = q_fix.evaluate("localStorage.getItem('cocos3d-handbook.v1.1')")
        assert healed and healed != '{bad json' and json.loads(healed)['read'], healed
        # Round-2 P0-2 回归：.observe 克隆图可点开灯箱，点击框内不误关，按 Esc 关闭。
        q_fix.goto(home+'chapters/01.html')
        q_fix.click('.observe > summary')
        q_fix.click('.observe img')
        assert q_fix.evaluate("document.querySelector('dialog').open") is True
        box = q_fix.locator('dialog').bounding_box()
        q_fix.mouse.click(box['x'] + box['width']/2, box['y'] + 12)
        assert q_fix.evaluate("document.querySelector('dialog').open") is True
        q_fix.keyboard.press('Escape')
        assert q_fix.evaluate("document.querySelector('dialog').open") is False
        q_fix.close()
        server.shutdown()
    browser.close()
    assert not errors,errors
print('离线导出、跨站合并、去重、错题重做、搜索、全书图片加载、实战草稿及开篇通过。')
