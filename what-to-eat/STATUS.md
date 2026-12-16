# 今天吃什麼 STATUS

- **網址**：https://peter81128249.github.io/tools/what-to-eat/
- **版本**：v1
- **發布**：push 到 main 就上線（GitHub Pages）

## 現況
- 單檔 `index.html`，用共用樣式 shared/ios.css。
- 早餐／午餐／晚餐／宵夜四類，seg 切換；按「抽」有輪播動畫，結果卡片＋「再抽一次」。
- 同一類連續兩次不會抽到同一項（清單只有 1 項時除外）。
- 設定頁：新增／刪除餐點、還原單類預設、外觀（自動／淺色／深色）。
- 資料存 localStorage（key `wte`），預設清單寫在 `DEFAULTS`。
- 主畫面圖示 `apple-touch-icon.png`（橘底碗筷）、`favicon.png`。

## 已知的坑
- 清除網站資料會還原成預設清單。
- 無 og 分享圖（LINE 分享只有網址）。

## 待辦
- （無）

## 已完成
- v1：抽籤、四類餐點、設定頁、深色模式、主畫面圖示。
