import io


def fix(path, pairs):
    with io.open(path, encoding='utf-8') as f:
        s = f.read()
    for a, b in pairs:
        if a not in s:
            print('MISS', path, repr(a))
        s = s.replace(a, b)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)


fix('src/db.nrqba', [
    ('public static function open() {', 'public static function open() -> ScoreBook {'),
    ('void function push_line(borrow mut ptr list.List<uint8> buf, int value) {',
     'void function push_line(borrow mut ptr list.List<uint8> buf) {'),
    ('    private string_owned path;', '    private string path;'),
    ('return ScoreBook { runs: trimmed, path: "" + location };',
     'return ScoreBook { runs: trimmed, path: location };'),
])

fix('src/ui.nrqba', [
    ('    let int slots = (w + gap) / (seg_w + gap);',
     '    var int slots = (w + gap) / (seg_w + gap);'),
])

fix('src/game.nrqba', [
    ('        let double rage = 1.0;', '        var double rage = 1.0;'),
    ('''        var canvas.Canvas sprite = self.player_level;
        if (self.pvy < -55.0) {
            sprite = self.player_climb;
        } else if (self.pvy > 55.0) {
            sprite = self.player_dive;
        }''',
     '''        var ptr canvas.Canvas sprite = &self.player_level;
        if (self.pvy < -55.0) {
            sprite = &self.player_climb;
        } else if (self.pvy > 55.0) {
            sprite = &self.player_dive;
        }'''),
    ('(*c).blit_tint(&sprite, px_i - 44 + offset, py_i - 24, palette.CREAM, (self.player_hit_flash * 500.0) as int);',
     '(*c).blit_tint(sprite, px_i - 44 + offset, py_i - 24, palette.CREAM, (self.player_hit_flash * 500.0) as int);'),
    ('        (*c).draw_line(nose_x - bx, py_i - by, nose_x + bx, py_i + by, palette.argb(150, 42, 38, 34));',
     '        (*c).draw_line((nose_x - bx) as int32, (py_i - by) as int32, (nose_x + bx) as int32, (py_i + by) as int32, palette.argb(150, 42, 38, 34));'),
])

print('done')
