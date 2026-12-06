"""Syllable splitter for the content packs.

1. A word already in the pack takes the pack's split (majority if it varies).
2. A word in overrides/<lang>.txt takes that split (one 'split|word' per line).
3. Otherwise a rule split learned from the pack: for every consonant run
   between two nuclei and every vowel run, the pack's most common split of
   that exact run is used; unseen runs fall back to a per-language default.
Rule-split words are reported so they can be read by eye.
"""
import json, re, os, collections, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))

VOW = {
    'sl': 'aeiou', 'hr': 'aeiou', 'sk': 'aeiouyáéíóúýäô',
    'ro': 'aeiouăâî', 'es': 'aeiouáéíóúü', 'fr': 'aeiouyàâéèêëîïôöùûüœæ',
    'de': 'aeiouyäöü', 'en': 'aeiouy',
}
UNITS = {
    'de': ['sch', 'ch', 'ck', 'ph', 'qu'],
    'fr': ['ch', 'ph', 'th', 'gn', 'qu', 'gu'],
    'es': ['ch', 'll', 'rr', 'qu', 'gu'],
    'sk': ['ch', 'dz', 'dž'],
    'hr': ['lj', 'nj', 'dž'],
    'ro': ['che', 'chi', 'ghe', 'ghi'],
    'en': ['sh', 'ch', 'th', 'ph', 'wh', 'ck'],
    'sl': [],
}
SYLLABIC = {'sl': 'r', 'hr': 'r', 'sk': 'rŕlĺ'}


def units(word, lang):
    w = word.lower()
    out, i = [], 0
    us = sorted(UNITS[lang], key=len, reverse=True)
    while i < len(w):
        for u in us:
            if lang == 'ro' and u in ('che', 'chi', 'ghe', 'ghi'):
                if w.startswith(u, i):
                    out.append(u[:2]); i += 2; break
                continue
            if lang in ('es', 'fr') and u in ('qu', 'gu'):
                # qu/gu before e/i are one consonant (the u is silent)
                if w.startswith(u, i) and i + 2 < len(w) and w[i + 2] in 'eiéíèêë':
                    out.append(u); i += 2; break
                continue
            if w.startswith(u, i):
                out.append(u); i += len(u); break
        else:
            out.append(w[i]); i += 1
    return out


def classes(us, lang):
    v = VOW[lang]
    cl = []
    for k, u in enumerate(us):
        cl.append('V' if (len(u) == 1 and u in v) else 'C')
    # y between vowels / word-initially before a vowel is a consonant
    for k, u in enumerate(us):
        if u == 'y' and lang in ('fr', 'es', 'en', 'de'):
            prevV = k > 0 and cl[k - 1] == 'V'
            nextV = k + 1 < len(us) and cl[k + 1] == 'V'
            if (k == 0 and nextV) or (prevV and nextV):
                cl[k] = 'C'
    if lang == 'es':
        for k, u in enumerate(us):  # final y after a vowel is part of the diphthong (hoy, muy)
            if u == 'y' and k == len(us) - 1 and k > 0 and cl[k - 1] == 'V':
                cl[k] = 'V'
    if lang == 'ro':
        # final -i after a consonant is not a syllable (lupi, mări); final -ii is one (copii)
        n = len(us)
        if n >= 2 and us[-1] == 'i':
            if cl[-2] == 'C' and 'V' in cl[:-1]:
                cl[-1] = 'C'
            elif us[-2] == 'i' and n >= 3 and cl[-3] == 'C':
                cl[-1] = 'C'
    # syllabic liquids between consonants (or word-initial before a consonant)
    if lang in SYLLABIC:
        for k, u in enumerate(us):
            if u in SYLLABIC[lang] and cl[k] == 'C':
                prevC = k == 0 or cl[k - 1] == 'C'
                nextC = k == len(us) - 1 or cl[k + 1] == 'C'
                if prevC and nextC and (k > 0 or k < len(us) - 1):
                    # not word-final after a vowel-less start like 'vr'? keep simple
                    if not (k == 0 and k == len(us) - 1):
                        cl[k] = 'V'
    if lang == 'en':
        # silent final e (time, stone) except consonant+le (little)
        n = len(us)
        if n >= 3 and us[-1] == 'e' and cl[-2] == 'C' and 'V' in cl[:-2]:
            if not (us[-2] == 'l' and cl[-3] == 'C'):
                cl[-1] = 'C'
    return cl


def runs(us, cl):
    """[(type, [units])] merged runs."""
    out = []
    for u, c in zip(us, cl):
        if out and out[-1][0] == c and not (c == 'V' and len(out[-1][1]) and False):
            out[-1][1].append(u)
        else:
            out.append([c, [u]])
    return out


def split_points(us, cl):
    """yield (kind, key, start_index, length) for internal C runs and V runs."""
    rs = runs(us, cl)
    pos = 0
    res = []
    for idx, (c, uu) in enumerate(rs):
        if c == 'C' and 0 < idx < len(rs) - 1:
            res.append(('C', tuple(uu), pos, len(uu)))
        if c == 'V' and len(uu) > 1:
            res.append(('V', tuple(uu), pos, len(uu)))
        pos += len(uu)
    return res


class Splitter:
    def __init__(self, lang):
        self.lang = lang
        self.dict = {}
        self.learn = collections.defaultdict(collections.Counter)
        self.onsets = set()
        pack = json.load(open(os.path.join(ROOT, 'content', f'{lang}.json')))
        cnt = collections.defaultdict(collections.Counter)
        for e in pack['entries']:
            sb = e.get('syllable_body')
            if not sb:
                continue
            for tok in re.findall(r"[\w|]+", sb):
                w = tok.replace('|', '')
                cnt[w.lower()][tok.lower()] += 1
        for w, c in cnt.items():
            self.dict[w] = c.most_common(1)[0][0]
        self.overrides = {}
        op = os.path.join(HERE, 'overrides', f'{lang}.txt')
        if os.path.exists(op):
            for line in open(op, encoding='utf-8'):
                line = line.split('#')[0].strip()
                if line:
                    self.overrides[line.replace('|', '').lower()] = line.lower()
        for w, s in self.dict.items():
            self._learn(w, s)

    def _learn(self, w, s):
        us = units(w, self.lang)
        if ''.join(us) != w:
            return
        # boundaries as unit indices
        b = set()
        acc = 0
        cuts = []
        for part in s.split('|')[:-1]:
            acc += len(part)
            cuts.append(acc)
        # map char cuts to unit cuts
        ci = 0
        uc = set()
        for k, u in enumerate(us):
            ci += len(u)
            if ci in cuts:
                uc.add(k + 1)
        if len(uc) != len(cuts):
            return  # a cut inside a unit; skip
        cl = classes(us, self.lang)
        rs = runs(us, cl)
        if rs and rs[0][0] == 'C':
            self.onsets.add(tuple(rs[0][1]))
        for kind, key, start, ln in split_points(us, cl):
            inside = tuple(sorted(c - start for c in uc if start < c < start + ln)) if kind == 'V' else \
                tuple(sorted(c - start for c in uc if start <= c <= start + ln))
            self.learn[(kind, key)][inside] += 1

    def default(self, kind, key):
        lang = self.lang
        if kind == 'V':
            if lang == 'hr':
                return tuple(range(1, len(key)))
            if lang == 'es':
                strong = 'aeoáéó'
                cuts = []
                for i in range(1, len(key)):
                    a, b = key[i - 1], key[i]
                    if (a in strong and b in strong) or a in 'íú' or b in 'íú':
                        cuts.append(i)
                return tuple(cuts)
            return ()
        n = len(key)
        if n == 1:
            return (0,)
        if lang == 'de':
            return (n - 1,)
        # maximal onset from word-initial clusters
        for k in range(0, n):
            if tuple(key[k:]) in self.onsets:
                return (k,)
        return (n - 1,)

    def rule_split(self, word):
        lang = self.lang
        us = units(word, lang)
        cl = classes(us, lang)
        if cl.count('V') == 0:
            return word, True
        cuts = set()
        unsure = False
        for kind, key, start, ln in split_points(us, cl):
            c = self.learn.get((kind, key))
            if c:
                inside, n = c.most_common(1)[0]
                if len(c) > 1 and n < 0.8 * sum(c.values()):
                    unsure = True
            else:
                inside = self.default(kind, key)
                unsure = True
            for i in inside:
                cuts.add(start + i)
        # build string with original casing
        out, ci = [], 0
        lens = [len(u) for u in us]
        pos = 0
        res = ''
        for k, u in enumerate(us):
            if k in cuts and k > 0:
                res += '|'
            res += word[pos:pos + len(u)]
            pos += len(u)
        return res, unsure

    def split(self, word):
        lw = word.lower()
        src = None
        if lw in self.overrides:
            s, src = self.overrides[lw], 'override'
        elif lw in self.dict:
            s, src = self.dict[lw], 'pack'
        else:
            s, unsure = self.rule_split(word)
            return s, ('rule?' if unsure else 'rule')
        # apply cuts to original casing
        res, i = '', 0
        for ch in s:
            if ch == '|':
                res += '|'
            else:
                res += word[i]; i += 1
        return res, src


def syllabify(text, sp, report=None):
    def rep(m):
        w = m.group(0)
        s, src = sp.split(w)
        if report is not None and src.startswith('rule'):
            report[w.lower()] = (s.lower(), src)
        return s
    return re.sub(r"\w+", rep, text)


if __name__ == '__main__':
    lang = sys.argv[1]
    sp = Splitter(lang)
    for w in sys.argv[2:]:
        print(w, *sp.split(w))
