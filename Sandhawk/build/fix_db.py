import io

path = 'src/db.nrqba'
with io.open(path, encoding='utf-8') as f:
    s = f.read()

start = s.index('int function parse_digits(string s) {')
end = s.index('void function sort_runs(')
new_parse = '''Run function parse_run(string line) {
    var Run r = Run {
        score: 0, wave: 0, kills: 0, shots: 0, hits: 0,
        bombs: 0, seconds: 0, combo: 0, difficulty: 0
    };
    let int n = text.code_point_count(line);
    var int field = 0;
    var int value = 0;
    var bool negative = false;
    var int i = 0;
    while (i <= n) {
        var bool sep = false;
        var int ch = 0;
        if (i < n) {
            ch = text.code_point_at(line, i);
            if (ch == 124) { sep = true; }
        } else {
            sep = true;
        }
        if (sep) {
            var int v = value;
            if (negative) { v = 0 - v; }
            if (field == 0) { r.score = v; }
            else if (field == 1) { r.wave = v; }
            else if (field == 2) { r.kills = v; }
            else if (field == 3) { r.shots = v; }
            else if (field == 4) { r.hits = v; }
            else if (field == 5) { r.bombs = v; }
            else if (field == 6) { r.seconds = v; }
            else if (field == 7) { r.combo = v; }
            else if (field == 8) { r.difficulty = v; }
            field = field + 1;
            value = 0;
            negative = false;
        } else if (ch == 45) {
            negative = true;
        } else if (ch >= 48 && ch <= 57) {
            value = value * 10 + (ch - 48);
        }
        i = i + 1;
    }
    return r;
}

'''
s = s[:start] + new_parse + s[end:]

old_block_start = s.index('                if (text.code_point_count(line) > 4) {')
old_block_end = s.index('                i = i + 1;', old_block_start)
new_block = '''                if (text.code_point_count(line) > 4) {
                    list.list_push<Run>(&runs, parse_run(line));
                }
'''
s = s[:old_block_start] + new_block + s[old_block_end:]

with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('db parse rewritten')
