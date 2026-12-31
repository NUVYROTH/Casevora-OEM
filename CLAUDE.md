# Casevoras 接單流程工具

**回覆擁有者一律用繁體中文。**

| 版本 | 位置 | 說明 |
|---|---|---|
| 網址版 | 本倉庫 `main`（GitHub Pages） | 公開，不含流程內容，開啟後匯入流程設定檔 |
| claude.ai 版 | https://claude.ai/artifact/WV8P6oSh8bTYBGpgjLFu2p | 私人，內嵌流程設定 |

- 原始檔只有一份：`index.html`，改了兩邊都要更新。
- claude.ai 版：`python3 tools/build_claude_html.py <流程設定檔.json> <暫存>/out.html`，用上面同一網址更新，capabilities 整組維持（少寫的會被收回）：
  `{"downloads":{},"user":{"scopes":["profile"]},"db":{"rules":[{"path":"cfg","read":"view","write":"admin"},{"path":"req","read":"admin","write":"admin"},{"path":"req/{self}","read":"view","write":"interact"},{"path":"case","read":"view","write":"interact"}]}}`
- 左側選單比照「品質衛生管理助手」：案件清單、流程圖、統計分析、最近刪除、常用選項、人員設定、使用說明。功能有改要一起改 `viewHelp`。
- claude.ai 版是共用資料＋人員身分（管理者、被授權者、可編輯、只能檢視）；網址版是單機本機儲存。
- **公司的流程內容（設定檔、原始流程圖、表單編號、人名）不能放進這個公開倉庫**（任何分支都不要）。設定檔由擁有者保管。
- 頁面上「資料只存在這台裝置的這個瀏覽器」的文案不能拿掉。
- 上線後在 `docs/開發紀錄.md` 最下面補一行。
