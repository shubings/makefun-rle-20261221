import os
import re

f = os.listdir('/input')[0]
d = open('/input/' + f, 'rb').read().strip()
n = len(d)
if n:
    # Count runs in C: byte i+1 of x ^ (x >> 8) is b[i+1] ^ b[i], so the
    # nonzero bytes are exactly the run starts.
    x = int.from_bytes(d, 'big')
    runs = n - (x ^ (x >> 8)).to_bytes(n, 'big').count(0)
    if runs * 12 > n * 11:
        # Almost every run is a single letter: interleave every letter
        # with '1' at C speed, then let one regex collapse the rare
        # runs of length two or more.
        out = bytearray(2 * n)
        out[::2] = d
        out[1::2] = b'1' * n
        res = re.sub(rb'([a-z])1(?:\1[1])+', 
                     lambda m: m.group(1) + str(len(m.group()) // 2).encode(),
                     bytes(out))
    else:
        # Otherwise a tight loop over the letters beats regex machinery:
        # it touches each byte once and only formats at run boundaries.
        buf = bytearray()
        append = buf.append
        prev = d[0]
        cnt = 1
        for ch in d[1:]:
            if ch == prev:
                cnt += 1
            else:
                append(prev)
                buf += str(cnt).encode()
                prev = ch
                cnt = 1
        append(prev)
        buf += str(cnt).encode()
        res = bytes(buf)
else:
    res = b''
open('/output/' + f[:-3] + '.out', 'wb').write(res + b'\n')
