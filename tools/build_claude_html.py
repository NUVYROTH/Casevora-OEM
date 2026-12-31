"""把 index.html 轉成 claude.ai 版（私人）要發布的檔案。

用法：python3 tools/build_claude_html.py 流程設定檔.json 輸出.html
流程設定檔是公司內部資料，不要放進公開倉庫。
"""
import json
import re
import sys

flow = json.load(open(sys.argv[1], encoding='utf-8'))
s = open('index.html', encoding='utf-8').read()
for a, b in (("const EMBEDDED_FLOW = null;", "const EMBEDDED_FLOW = %s;" % json.dumps(flow, ensure_ascii=False).replace('<', '\\u003c')),
             ("const IN_CLAUDE = false;", "const IN_CLAUDE = true;")):
    assert s.count(a) == 1
    s = s.replace(a, b)
s = s.replace('<title>', '<title>', 1)
s = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="客戶 OEM/ODM 接單流程的泳道圖操作工具：開客戶案件、點步驟打字填寫、判斷分支、追蹤進度、備份紀錄。深藍與米色版面。">', s, count=1)
open(sys.argv[2], 'w', encoding='utf-8').write(s)
