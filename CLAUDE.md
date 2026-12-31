# Casevoras 接單流程工具

**回覆擁有者一律用繁體中文。**

| 版本 | 位置 | 說明 |
|---|---|---|
| 網址版 | 本倉庫 `main`（GitHub Pages） | 公開，不含流程內容，開啟後匯入流程設定檔 |
| claude.ai 版 | https://claude.ai/artifact/WV8P6oSh8bTYBGpgjLFu2p | 私人，內嵌流程設定 |

- 原始檔只有一份：`index.html`，改了兩邊都要更新。
- claude.ai 版：`python3 tools/build_claude_html.py <流程設定檔.json> <暫存>/out.html`，用上面同一網址更新，capabilities 維持 `{"downloads": true}`。
- **公司的流程內容（設定檔、原始流程圖、表單編號、人名）不能放進這個公開倉庫**（任何分支都不要）。設定檔由擁有者保管。
- 頁面上「資料只存在這台裝置的這個瀏覽器」的文案不能拿掉。
- 上線後在 `docs/開發紀錄.md` 最下面補一行。
