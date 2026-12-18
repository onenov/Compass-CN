#!/usr/bin/env python3
"""Generate the two Compass UI sources for macOS zh-CN packaging.

Keep the pinned UI submodule clean. The Chinese columns are the fork's
Unicode CLDR annotations, distributed under third_party/compass_ui/emoji/LICENSE.
"""
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
web = here.parents[1] / 'third_party/compass_ui/web'


def prepare(out):
    zh = json.loads((here / 'emoji_zh-CN.json').read_text())
    used = set()

    def group(match):
        rows = []
        for line in json.loads(match[1]).splitlines():
            emoji, name, keywords = line.split('\t')
            rows.append('\t'.join([emoji, name, keywords, *zh[emoji]]))
            used.add(emoji)
        return '    emoji: ' + json.dumps('\n'.join(rows), ensure_ascii=False) + ','

    data = (web / 'emoji_data.ts').read_text()
    data = re.sub(r'^    emoji: (".+"),$', group, data, flags=re.M)
    if not used or used != zh.keys():
        raise ValueError('Update the Chinese emoji annotations for this Compass UI revision')
    picker = (web / 'emoji_picker.ts').read_text()
    edits = [
        ('  groupsPromise ??=', '''  const lang = document.documentElement.lang || navigator.language;
  const simplifiedChinese = new Intl.Locale(lang).maximize().script === 'Hans';
  groupsPromise ??='''),
        (r"const [emoji, name, keywords] = line.split('\t');",
         r"""const [emoji, english, keywords, chinese, chineseKeywords] = line.split('\t');
                   const name = simplifiedChinese && chinese ? chinese : english;"""),
        ('${name} ${keywords}',
         "${english} ${keywords} ${simplifiedChinese ? chinese + ' ' + chineseKeywords : ''}"),
    ]
    for old, new in edits:
        if picker.count(old) != 1:
            raise ValueError('Check emoji picker changes in Compass UI')
        picker = picker.replace(old, new)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'emoji_data.ts').write_text(data)
    (out / 'emoji_picker.ts').write_text(picker)


if __name__ == '__main__':
    prepare(Path(sys.argv[1]))
