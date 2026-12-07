import io
import re
import glob
import os

pat = re.compile(
    r'(?P<prefix>(?:public\s+|private\s+)?(?:static\s+)?)'
    r'(?P<ret>void|bool|int|double|string|int32|uint32|uint64|float)\s+function\s+'
    r'(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\((?P<args>.*?)\)\s*->\s*'
    r'[A-Za-z_][A-Za-z0-9_.<>\[\]]*\s*\{',
    re.S,
)

for path in glob.glob('src/*.nrqba'):
    with io.open(path, encoding='utf-8') as f:
        text = f.read()
    new, n = pat.subn(
        lambda m: m.group('prefix') + m.group('ret') + ' function ' + m.group('name')
        + '(' + m.group('args') + ') {',
        text,
    )
    if n:
        with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(new)
        print(path, 'fixed', n)
