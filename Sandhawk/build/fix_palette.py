import io
import re

path = 'src/palette.nrqba'
with io.open(path, encoding='utf-8') as f:
    text = f.read()

text = text.replace('(col & 0x00FFFFFF)', '(col & (0x00FFFFFF as uint32))')
text = re.sub(r'return (0x[0-9A-Fa-f]{8});', r'return \1 as uint32;', text)

with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('palette fixed')
