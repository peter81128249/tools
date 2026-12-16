# 匯率查詢 STATUS

- **網址**：https://peter81128249.github.io/tools/fx-rate/
- **版本**：v2
- **發布**：push 到 main 就上線（GitHub Pages，main 根目錄）

## 現況
- 主要外幣對台幣的中間價＋折線圖；設定頁可切深色模式、逐一顯示／隱藏幣別，資料來源放在設定頁裡。
- 資料：`scripts/fetch_rates.py` 抓 open.er-api.com，寫入 `data/latest.json`、`data/history.json`。
- 排程：根目錄 `.github/workflows/update.yml`，每 3 小時跑一次，有變動才 commit。
- 主畫面圖示 `apple-touch-icon.png`、LINE 分享圖 `og.png`（og 網址寫死在 index.html）。

## 已知的坑
- 網址從 `/fx-rate/` 搬到 `/tools/fx-rate/`（2026-12-16），舊網址不會轉址；iPhone 主畫面圖示要重新加。
- 排程的路徑都以 repo 根目錄為準（`fx-rate/scripts/...`、`fx-rate/data`）。

## 待辦
- （無）

## 已完成
- v2：改用共用樣式 shared/ios.css（卡片圓角 12、分隔線從文字左緣開始）。
- v1：中間價列表＋詳情圖表、設定頁、主畫面圖示與分享預覽圖、搬進 tools repo。
