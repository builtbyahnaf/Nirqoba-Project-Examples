import io

path = 'src/gfx.nrqba'
with io.open(path, encoding='utf-8') as f:
    s = f.read()

unused = '''    private int function table_at_unused(borrow ptr list.List<int> table, int world_x) {
        var int idx = world_x % TABLE_LEN;
        if (idx < 0) { idx = idx + TABLE_LEN; }
        return list.list_get<int>(table, idx);
    }

'''
assert unused in s
s = s.replace(unused, '')

start = s.index('    private void function paint_layer(')
end = s.index('    public void function draw(')
paint = s[start:end]
s = s[:start] + s[end:]

# Re-indent the method body by four spaces less and turn it into a free function.
paint = paint.replace('self.table_at(', 'table_at(')
lines = paint.split('\n')
lines = [(ln[4:] if ln.startswith('    ') else ln) for ln in lines]
paint = '\n'.join(lines)
paint = paint.replace('private void function paint_layer(', 'void function paint_layer(')

s = s.replace('self.paint_layer(', 'paint_layer(')

free = '''
int function table_at(borrow ptr list.List<int> table, int world_x) {
    var int idx = world_x % TABLE_LEN;
    if (idx < 0) { idx = idx + TABLE_LEN; }
    return list.list_get<int>(table, idx);
}

''' + paint.rstrip() + '\n'

s = s.rstrip('\n') + '\n' + free

with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('gfx restructured')
