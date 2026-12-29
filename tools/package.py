"""生成可离线阅读的 ZIP 和 SHA-256 文件。"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
docs = root/'docs'
dist = root/'dist'
dist.mkdir(exist_ok=True)
name = '3d-with-ai-1.0.0'
target = dist/(name+'.zip')
files = ['index.html','preface.html','start.html','first-game.html','credits.html',
         'assets/cover.png','assets/reader.css','assets/progress.js',
         'licenses/MIT.txt','licenses/CC-BY-SA-4.0.txt']
files += [f'chapters/{i:02}.html' for i in range(1,26)]
manifest = (root/'editorial/images.tsv').read_text().splitlines()[1:]
for row in manifest:
    path,_,digest,_ = row.split('\t')
    if sha256((root/path).read_bytes()).hexdigest()!=digest:
        raise ValueError(path)
    if path.startswith('docs/assets/images/'):
        files.append(path[5:])
if len(set(files))!=155:
    raise ValueError('请核对图像清单与章节数量')

def put(path, data):
    info = ZipInfo(name+'/'+path)
    info.external_attr = 0o100644 << 16
    archive.writestr(info, data, compress_type=ZIP_DEFLATED)

with ZipFile(target,'w') as archive:
    for path in sorted(files):
        file = docs/path
        if file.resolve()!=file or not file.is_relative_to(docs) or '..' in file.parts:
            raise ValueError(path)
        put(path,file.read_bytes())
    put('LICENSE',(root/'LICENSE').read_bytes())
    put('ATTRIBUTION.md',(root/'ATTRIBUTION.md').read_bytes())
    put('CHANGELOG.md',(root/'CHANGELOG.md').read_bytes())
    put('editorial/images.tsv',(root/'editorial/images.tsv').read_bytes())
    put('阅读说明.txt','《看懂 3D，带 AI 做游戏》1.0.0 离线阅读包。\n完整解压后打开 index.html。授权见 credits.html、LICENSE、ATTRIBUTION.md 与 editorial/images.tsv。版本记录见 CHANGELOG.md。\n换设备前请从目录导出 JSON 备份。若记录不同步，请在解压目录运行 python3 -m http.server 8040 --bind 127.0.0.1 并始终访问 http://127.0.0.1:8040/ 。')
with ZipFile(target) as archive:
    if archive.testzip() is not None:
        raise ValueError('压缩包校验失败')
checksum = sha256(target.read_bytes()).hexdigest()
target.with_suffix('.zip.sha256').write_text(checksum+'  '+target.name+'\n')
print(target,checksum)
