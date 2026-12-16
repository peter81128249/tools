#!/usr/bin/env python3
"""抓取 TWD 中間價（open.er-api.com），寫入 data/*.json。"""
import json, urllib.request, datetime, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
URL = "https://open.er-api.com/v6/latest/TWD"
CURRENCIES = ["USD", "JPY", "EUR", "CNY", "HKD", "GBP", "AUD", "KRW"]
NAMES = {"USD": "美元", "JPY": "日圓", "EUR": "歐元", "CNY": "人民幣",
         "HKD": "港幣", "GBP": "英鎊", "AUD": "澳幣", "KRW": "韓元"}
KEEP = 400  # 歷史最多保留點數（來源約每日一筆，約 13 個月；超過自動刪除最舊的）


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "fx-rate-page/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        src = json.load(r)
    if src.get("result") != "success":
        sys.exit("來源回傳失敗: %s" % src.get("error-type"))

    src_time = datetime.datetime.fromtimestamp(src["time_last_update_unix"], datetime.timezone.utc)
    mid = {c: 1.0 / src["rates"][c] for c in CURRENCIES}  # 1 單位外幣 = ? TWD

    hist_path = DATA / "history.json"
    hist = json.loads(hist_path.read_text()) if hist_path.exists() else []
    t = src_time.isoformat()
    if not hist or hist[-1]["t"] != t:
        hist.append({"t": t, "mid": {c: round(v, 6) for c, v in mid.items()}})
        hist = hist[-KEEP:]
        hist_path.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":")))
    prev = hist[-2]["mid"] if len(hist) >= 2 else None

    cur = {}
    for c in CURRENCIES:
        m = mid[c]
        cur[c] = {
            "name": NAMES[c], "mid": round(m, 6),
            "chg": round((m / prev[c] - 1) * 100, 2) if prev else 0.0,
        }
    latest = {
        "source": "open.er-api.com（中間價）",
        "sourceTime": t,
        "fetchedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "currencies": cur,
    }
    (DATA / "latest.json").write_text(json.dumps(latest, ensure_ascii=False, indent=1))
    print("OK", t, {c: round(v, 4) for c, v in mid.items()})


if __name__ == "__main__":
    main()
