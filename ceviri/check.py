"""Ceviri parcasi kontrolu: python check.py ceviri_girdi.txt parca.txt BAS SON
Numara, sure butcesi ve | ile belirlenen ekran satirlarini kontrol eder."""
import re, sys
EKRAN_SINIRI = 46

girdi, f, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if a < 1 or b < a:
    sys.exit('Gecersiz satir araligi')
lim = {}
for l in open(girdi, encoding='utf-8'):
    m = re.match(r'(\d{4}) \[([\d.]+)s\|(\d+)\]', l)
    if m: lim[int(m.group(1))] = int(m.group(3))
got, bad = {}, 0
for l in open(f, encoding='utf-8'):
    l = l.rstrip('\n')
    m = re.match(r'(\d{4}) (.+)$', l)
    if not m or not m.group(2).strip():
        print('FORMAT:', l)
        bad += 1
        continue
    n = int(m.group(1))
    if n in got: print('DUP', n); bad += 1
    got[n] = m.group(2)
miss = [n for n in range(a, b + 1) if n not in got]
extra = [n for n in got if not a <= n <= b]
if miss: print('MISSING', miss[:30]); bad += 1
if extra: print('EXTRA', extra[:30]); bad += 1
if list(got) != sorted(got):
    print('ORDER: satir numaralari sirali olmali')
    bad += 1
limitsiz = [n for n in range(a, b + 1) if n not in lim]
if limitsiz:
    print('MISSING LIMIT', limitsiz[:30])
    bad += 1
for n, t in sorted(got.items()):
    if t.strip() == '-': continue
    metin = re.sub(r'</?i>', '', t)
    L = len(metin.replace('|', ''))   # sarki sozu italik etiketi sayilmaz
    if n in lim and L > lim[n]:
        print(f'LONG {n:04d} {L}>{lim[n]}: {t}')
        bad += 1
    # Elle bölünen metni pipeline.wrap tekrar bölmez. Otomatik bölmeyi gerçek SRT denetler.
    if '|' in metin:
        satirlar = [' '.join(s.split()) for s in metin.split('|')]
        if len(satirlar) != 2 or not all(satirlar):
            print(f'LINES {n:04d}: {t}')
            bad += 1
        elif (en_uzun := max(map(len, satirlar))) > EKRAN_SINIRI:
            print(f'LONG SCREEN {n:04d} {en_uzun}>{EKRAN_SINIRI}: {t}')
            bad += 1
print('OK' if not bad else 'ERRORS', len(got), 'lines')
sys.exit(1 if bad else 0)
