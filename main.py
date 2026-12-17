import os
from array import array

_T = bytes(1 if i in (35, 10) else 0 for i in range(256))

def _expand(front, d1, d2, wall, stride, n, lv, best):
    nf = []
    ap = nf.append
    for p in front:
        nb = p - 1
        if nb >= 0 and not wall[nb] and not d1[nb]:
            if d2[nb]:
                c = lv + d2[nb] - 1
                if best < 0 or c < best: best = c
            d1[nb] = lv + 1; ap(nb)
        nb = p + 1
        if nb < n and not wall[nb] and not d1[nb]:
            if d2[nb]:
                c = lv + d2[nb] - 1
                if best < 0 or c < best: best = c
            d1[nb] = lv + 1; ap(nb)
        nb = p - stride
        if nb >= 0 and not wall[nb] and not d1[nb]:
            if d2[nb]:
                c = lv + d2[nb] - 1
                if best < 0 or c < best: best = c
            d1[nb] = lv + 1; ap(nb)
        nb = p + stride
        if nb < n and not wall[nb] and not d1[nb]:
            if d2[nb]:
                c = lv + d2[nb] - 1
                if best < 0 or c < best: best = c
            d1[nb] = lv + 1; ap(nb)
    return nf, best

def solve_block(b):
    nl = b.find(10)
    stride = (nl + 1) if nl >= 0 else (len(b) + 1)
    s = b.find(83)
    e = b.find(69)
    if s < 0 or e < 0:
        return -1
    n = len(b)
    wall = b.translate(_T)
    da = array('i', bytes(4 * n)); da[s] = 1
    db = array('i', bytes(4 * n)); db[e] = 1
    fa = [s]; fb = [e]
    la = lb = 0
    best = -1
    while fa and fb:
        if len(fa) <= len(fb):
            la += 1
            fa, best = _expand(fa, da, db, wall, stride, n, la, best)
        else:
            lb += 1
            fb, best = _expand(fb, db, da, wall, stride, n, lb, best)
        if best >= 0 and la + lb + 1 >= best:
            return best
    return best

def main():
    inp = os.listdir('/input')[0]
    with open('/input/' + inp, 'rb') as f:
        data = f.read()
    blocks = data.rstrip(b'\n').split(b'\n\n')
    out = '\n'.join(str(solve_block(b)) for b in blocks if b)
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + inp.rsplit('.', 1)[0] + '.out', 'w') as f:
        f.write(out + '\n')

main()
