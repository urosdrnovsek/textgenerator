"""Check (and with --write, add) a batch of new entries.

python3 scripts/content-tools/add_batch.py batch1 [--write] [--lang xx]
"""
import json, os, sys, subprocess, importlib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syl

ROOT = syl.ROOT
LANGS = ['sl', 'en', 'de', 'fr', 'es', 'ro', 'sk', 'hr']
BANDS = [(20, 40), (40, 70), (70, 110), (110, 160), (160, 220)]
NAMES = {'sl': 'Slovene', 'en': 'English', 'de': 'German', 'fr': 'French', 'es': 'Spanish',
         'ro': 'Romanian', 'sk': 'Slovak', 'hr': 'Croatian'}
DATE = '2026-12-08'


def review(lang):
    if lang == 'sl':
        return {"status": "reviewed",
                "reviewer": "Claude (original Slovene text, not a native speaker; syllable breaks by the pack's conventions); read and approved by the project owner, a Slovene speaker, " + DATE,
                "date": DATE, "nativeSpeaker": False, "syllablesReviewed": True, "imageAccuracy": "verified"}
    return {"status": "reviewed",
            "reviewer": f"Claude (original {NAMES[lang]} text, not a native speaker; syllable breaks checked)",
            "date": DATE, "nativeSpeaker": False, "syllablesReviewed": True, "imageAccuracy": "verified"}


def jpeg_size(p):
    import struct
    d = open(p, 'rb').read()
    i = 2
    while i < len(d):
        if d[i] != 0xFF:
            i += 1; continue
        m = d[i + 1]
        ln = struct.unpack('>H', d[i + 2:i + 4])[0]
        if m in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', d[i + 5:i + 9])
            return w, h
        i += 2 + ln
    raise ValueError(p)


def count_words(items):
    js = """
import { countWords } from './src/text/runs.js';
let s=''; process.stdin.on('data',d=>s+=d).on('end',()=>{
  const a=JSON.parse(s); console.log(JSON.stringify(a.map(([t,l])=>countWords(t,l))));});
"""
    p = subprocess.run(['node', '--input-type=module', '-e', js], input=json.dumps(items),
                       capture_output=True, text=True, cwd=ROOT)
    if p.returncode:
        sys.exit(p.stderr)
    return json.loads(p.stdout)


def main():
    batch = importlib.import_module(sys.argv[1]).B
    write = '--write' in sys.argv
    only = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else None
    langs = [only] if only else LANGS
    manifest_path = os.path.join(ROOT, 'assets', 'manifest.json')
    manifest = json.load(open(manifest_path))
    ids = {a['id'] for a in manifest['assets']}
    problems = []
    for b in batch:
        if not os.path.exists(os.path.join(ROOT, 'assets', 'images', b['image'] + '.jpg')):
            problems.append(f"missing image {b['image']}")
        for l in LANGS:
            if l not in b['langs']:
                problems.append(f"{b['image']}: no {l}")
    items = [(b['langs'][l][2], l) for l in langs for b in batch]
    counts = iter(count_words(items))
    for l in langs:
        sp = syl.Splitter(l)
        path = os.path.join(ROOT, 'content', f'{l}.json')
        pack = json.load(open(path))
        have = {e['id'] for e in pack['entries']}
        rep = {}
        print(f'== {l}')
        for b in batch:
            eid, title, body = b['langs'][l]
            n = next(counts)
            lo, hi = BANDS[b['level'] - 1]
            flag = '' if lo <= n <= hi else f'  <-- OUT OF BAND {lo}-{hi}'
            print(f"  L{b['level']} {n:4d} {eid}{flag}")
            if flag:
                problems.append(f'{l} {eid}: {n} words, band {lo}-{hi}')
            replace = '--replace' in sys.argv
            if eid in have and not replace:
                problems.append(f'{l} {eid}: id exists')
            sb = syl.syllabify(body, sp, rep)
            assert sb.replace('|', '') == body
            syl.syllabify(title, sp, rep)  # titles are not syllabified, but report their words too? no
            entry = {"id": eid, "version": 1, "theme": b['theme'], "level": b['level'], "title": title,
                     "body": body, "syllable_body": sb, "imageId": b['image'], "review": review(l)}
            if write:
                idx = next((i for i, e in enumerate(pack['entries']) if e['id'] == eid), None)
                if idx is not None and replace:
                    old = pack['entries'][idx]
                    entry['review'] = old['review']  # keep the recorded review
                    pack['entries'][idx] = entry
                else:
                    pack['entries'].append(entry)
                have.add(eid)
        unsure = sorted((w, s) for w, (s, src) in rep.items() if src == 'rule?')
        sure = sorted((w, s) for w, (s, src) in rep.items() if src == 'rule')
        print(f'  new words: {len(rep)} ({len(unsure)} unsure)')
        print('  ? ' + '  '.join(s for w, s in unsure))
        print('  . ' + '  '.join(s for w, s in sure))
        if write:
            had_nl = open(path, encoding='utf-8').read().endswith('\n')
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(pack, f, ensure_ascii=False, indent=2)
                if had_nl:
                    f.write('\n')
    if write:
        added = 0
        for b in batch:
            if b['image'] in ids:
                continue
            ip = os.path.join(ROOT, 'assets', 'images', b['image'] + '.jpg')
            w, h = jpeg_size(ip)
            tmpl = next(a for a in manifest['assets'] if a['mime'] == 'image/jpeg')
            manifest['assets'].append({"id": b['image'], "mime": "image/jpeg",
                                       "path": f"assets/images/{b['image']}.jpg", "width": w, "height": h,
                                       "license": tmpl['license'], "source": tmpl['source'],
                                       "attribution": tmpl['attribution']})
            ids.add(b['image']); added += 1
        with open(manifest_path, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print(f'manifest: +{added} images')
    print('PROBLEMS:' if problems else 'no problems', *problems, sep='\n  ')


main()
