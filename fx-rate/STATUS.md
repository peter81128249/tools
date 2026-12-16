# 匯率查詢 STATUS

- **網址**：https://peter81128249.github.io/tools/fx-rate/
- **版本**：v5
- **發布**：push 到 main 就上線（GitHub Pages，main 根目錄）

## 現況
- 主要外幣對台幣的中間價＋折線圖；設定頁可切深色模式、逐一顯示／隱藏幣別，資料來源放在設定頁裡。
- 資料：`scripts/fetch_rates.py` 抓 open.er-api.com，寫入 `data/latest.json`、`data/history.json`。
- 排程：根目錄 `.github/workflows/update.yml`，每 3 小時跑一次，有變動才 commit。
- 歷史：已用 `scripts/backfill_history.py` 補入 2025-12-16 起約 1 年的每日中間價（來源 fawazahmed0/currency-api；2026-12-03 該日來源缺資料）。`KEEP=800`（約 2 年）。
- 圖表：可切 1 週／1 個月／3 個月／1 年；按住圖表左右拖曳（pointer events，touch-action:pan-y）顯示該日日期與價格，趨勢延伸段顯示推算值與範圍；可開「趨勢延伸」（近 30 天線性趨勢＋近 90 天波動，未來 30 天的 80% 範圍，僅供參考，預設關）。
- 主畫面圖示 `apple-touch-icon.png`、LINE 分享圖 `og.png`（og 網址寫死在 index.html）。

## 已知的坑
- 來源一天只更新一次，所以沒有「1 天」盤中走勢；排程每 3 小時檢查，但 GitHub 排程會延後（實測約 40 分鐘）。
- 網址從 `/fx-rate/` 搬到 `/tools/fx-rate/`（2026-12-16），舊網址不會轉址；iPhone 主畫面圖示要重新加。
- 兩個資料來源（open.er-api 每日更新、fawazahmed0 歷史）數值很接近但不完全相同，接合處可能有小跳動。
- 排程的路徑都以 repo 根目錄為準（`fx-rate/scripts/...`、`fx-rate/data`）。

## 待辦
- （無）

## 已完成
- v5：App 手感（shared/ios.css）：不能選取文字、不跳長按選單、雙擊不放大；雙指縮放保留。what-to-eat 同樣受影響（輸入框仍可選取）。
- v4：圖表拖曳看每日價格、範圍加「1 週」、設定頁顯示「上次自動檢查」時間。
- v3：補 1 年歷史資料、時間範圍切換、趨勢延伸（範圍帶）。
- v2：改用共用樣式 shared/ios.css（卡片圓角 12、分隔線從文字左緣開始）。
- v1：中間價列表＋詳情圖表、設定頁、主畫面圖示與分享預覽圖、搬進 tools repo。
