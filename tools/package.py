# SPDX-License-Identifier: MIT
"""生成可离线阅读的 ZIP 和 SHA-256 文件，并校验包内资产指纹与相对链接。"""
import argparse
import re
from hashlib import sha256
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

REPO_BLOB = 'https://github.com/odinxu/3d-with-ai/blob/main/'


def build_offline_license(text: str) -> str:
    return text.replace('docs/licenses/', 'licenses/')


def build_offline_attribution(text: str) -> str:
    text = text.replace('docs/licenses/', 'licenses/')
    text = text.replace('docs/assets/images/', 'assets/images/')
    text = text.replace('(tools/技术插图.py)', f'({REPO_BLOB}tools/技术插图.py)')
    text = text.replace('(tools/生成校准球.py)', f'({REPO_BLOB}tools/生成校准球.py)')
    text = text.replace('(docs/assets/social-preview.jpg)', f'({REPO_BLOB}docs/assets/social-preview.jpg)')
    note = '\n> 离线阅读包注：生成器源码与社交预览图仅随 GitHub 仓库分发，相关链接已指向仓库在线地址；本包内图片清单见 `editorial/images.tsv`。\n'
    return text + note


def build_offline_changelog(text: str) -> str:
    return text.replace('[阅读说明](README.md)', '[阅读说明](阅读说明.txt)')


def build_offline_images_tsv(text: str) -> str:
    lines = text.splitlines()
    out = [lines[0]]
    for row in lines[1:]:
        parts = row.split('\t')
        path = parts[0]
        if path == 'docs/assets/social-preview.jpg':
            continue
        if path.startswith('docs/'):
            parts[0] = path[5:]
        out.append('\t'.join(parts))
    return '\n'.join(out) + '\n'


def verify_zip_compliance(target: Path, prefix: str) -> None:
    with ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise ValueError('压缩包校验失败')
        names = set(archive.namelist())
        tsv_lines = archive.read(f'{prefix}/editorial/images.tsv').decode('utf-8').splitlines()[1:]
        for row in tsv_lines:
            rel_path, _, digest, _ = row.split('\t')
            member = f'{prefix}/{rel_path}'
            if member not in names:
                raise ValueError(f'离线包 images.tsv 路径缺失: {rel_path}')
            actual = sha256(archive.read(member)).hexdigest()
            if actual != digest:
                raise ValueError(f'离线包 SHA-256 不一致: {rel_path}')
        for doc_name in ('ATTRIBUTION.md', 'CHANGELOG.md'):
            content = archive.read(f'{prefix}/{doc_name}').decode('utf-8')
            for link in re.findall(r'\]\(([^)]+)\)', content):
                parts = urlsplit(link)
                if parts.scheme in ('https', 'http', 'mailto') or not parts.path:
                    continue
                rel = unquote(parts.path).rstrip('/')
                cand_file = f'{prefix}/{rel}'
                cand_dir = f'{prefix}/{rel}/'
                if cand_file not in names and not any(n.startswith(cand_dir) for n in names):
                    raise ValueError(f'离线包 {doc_name} 存在断链: {link}')


def main() -> None:
    parser = argparse.ArgumentParser(description='打包离线阅读 ZIP')
    parser.add_argument('--version', default='1.1.0', help='发行版本号（默认 1.1.0）')
    args = parser.parse_args()
    version = args.version.lstrip('v')

    root = Path(__file__).resolve().parents[1]
    docs = root / 'docs'
    dist = root / 'dist'
    dist.mkdir(exist_ok=True)
    name = f'3d-with-ai-{version}'
    target = dist / (name + '.zip')
    files = [
        'index.html', 'preface.html', 'start.html', 'first-game.html', 'credits.html',
        'assets/cover.png', 'assets/reader.css', 'assets/progress.js',
        'licenses/MIT.txt', 'licenses/CC-BY-SA-4.0.txt',
    ]
    files += [f'chapters/{i:02}.html' for i in range(1, 26)]
    manifest = (root / 'editorial/images.tsv').read_text(encoding='utf-8').splitlines()[1:]
    for row in manifest:
        path, _, digest, _ = row.split('\t')
        if sha256((root / path).read_bytes()).hexdigest() != digest:
            raise ValueError(path)
        if path.startswith('docs/assets/images/'):
            files.append(path[5:])
    if len(set(files)) != 155:
        raise ValueError('请核对图像清单与章节数量')

    def put(archive: ZipFile, path: str, data: bytes) -> None:
        info = ZipInfo(name + '/' + path)
        info.external_attr = 0o100644 << 16
        archive.writestr(info, data, compress_type=ZIP_DEFLATED)

    with ZipFile(target, 'w') as archive:
        for path in sorted(files):
            file = docs / path
            if file.resolve() != file or not file.is_relative_to(docs) or '..' in file.parts:
                raise ValueError(path)
            put(archive, path, file.read_bytes())
        put(archive, 'LICENSE', build_offline_license((root / 'LICENSE').read_text(encoding='utf-8')).encode('utf-8'))
        put(archive, 'ATTRIBUTION.md', build_offline_attribution((root / 'ATTRIBUTION.md').read_text(encoding='utf-8')).encode('utf-8'))
        put(archive, 'CHANGELOG.md', build_offline_changelog((root / 'CHANGELOG.md').read_text(encoding='utf-8')).encode('utf-8'))
        put(archive, 'editorial/images.tsv', build_offline_images_tsv((root / 'editorial/images.tsv').read_text(encoding='utf-8')).encode('utf-8'))
        put(
            archive,
            '阅读说明.txt',
            f'《看懂 3D，带 AI 做游戏》{version} 离线阅读包。\n'
            '完整解压后打开 index.html。授权见 credits.html、LICENSE、ATTRIBUTION.md 与 editorial/images.tsv。版本记录见 CHANGELOG.md。\n'
            '换设备前请从目录导出 JSON 备份。若记录不同步，请在解压目录运行 python3 -m http.server 8040 --bind 127.0.0.1 并始终访问 http://127.0.0.1:8040/ 。'.encode('utf-8'),
        )
    verify_zip_compliance(target, name)
    checksum = sha256(target.read_bytes()).hexdigest()
    target.with_suffix('.zip.sha256').write_text(checksum + '  ' + target.name + '\n', encoding='utf-8')
    print(target, checksum)


if __name__ == '__main__':
    main()
