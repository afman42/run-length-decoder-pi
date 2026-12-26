"""Decode run-length inputs: one line of letter+count pairs -> repeated letters + LF.

Method: decode the whole file to str, drop digits/LF with one translate to get
the letters, turn letters/LF into spaces with a second translate and split() to
get the count tokens in C, memoise str->int for the distinct counts only, then
join and encode. Everything in the hot path is a C-level map/join.
"""

import os

_IN = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

_DROP = str.maketrans("", "", "0123456789\n")
_SPACE = str.maketrans("abcdefghijklmnopqrstuvwxyz\n", " " * 27)


def decode(data):
    s = data.decode()
    counts = s.translate(_SPACE).split()
    letters = s.translate(_DROP)
    cache = dict.fromkeys(counts)
    for key in cache:
        cache[key] = int(key)
    return "".join(map(str.__mul__, letters, map(cache.__getitem__, counts))).encode()


def read_all(fd):
    chunk = os.read(fd, 1 << 20)
    if len(chunk) < 1 << 20:
        return chunk
    parts = [chunk]
    while True:
        more = os.read(fd, 1 << 20)
        if not more:
            return b"".join(parts)
        parts.append(more)


def main():
    if _OUT != "/output" and not os.path.isdir(_OUT):
        os.makedirs(_OUT, exist_ok=True)
    for name in os.listdir(_IN):
        if not name.endswith(".in"):
            continue
        fd = os.open(os.path.join(_IN, name), os.O_RDONLY)
        try:
            data = read_all(fd)
        finally:
            os.close(fd)
        out = decode(data)
        path = os.path.join(_OUT, name[:-3] + ".out")
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.writev(fd, [out, b"\n"])
            os.fchmod(fd, 0o644)
        finally:
            os.close(fd)


if __name__ == "__main__":
    main()
