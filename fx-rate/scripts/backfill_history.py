#!/usr/bin/env python3
"""補歷史資料：從 fawazahmed0/currency-api 的每日快照匯入過去 N 天的 TWD 中間價，與 data/history.json 合併。
用法：python3 fx-rate/scripts/backfill_history.py [天數，預設 365]
"""
import json, sys, time, datetime, pathlib, urllib.request
from concurrent.futures import ThreadPoolExecutor

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
CUR = ["USD", "JPY", "EUR", "CNY", "HKD", "GBP", "AUD", "KRW"]
URLS = ["https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{d}/v1/currencies/twd.json",
        "https://{d}.currency-api.pages.dev/v1/currencies/twd.json"]


def one(d):
    for tpl in URLS:
        for _ in range(2):
            try:
                with urllib.request.urlopen(urllib.request.Request(tpl.format(d=d), headers={"User-Agent": "fx-rate-page/1.0"}), timeout=30) as r:
                    j = json.load(r)
                rates = j["twd"]
                return d, {c: round(1.0 / rates[c.lower()], 6) for c in CUR}
            except Exception:
                time.sleep(1)
    return d, None


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 365
    today = datetime.datetime.now(datetime.timezone.utc).date()
    dates = [(today - datetime.timedelta(days=i)).isoformat() for i in range(1, days + 1)]
    path = DATA / "history.json"
    hist = json.loads(path.read_text()) if path.exists() else []
    have = {h["t"][:10] for h in hist}
    todo = [d for d in dates if d not in have]
    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(one, todo))
    ok = [(d, m) for d, m in res if m]
    miss = [d for d, m in res if not m]
    hist += [{"t": d + "T00:00:00+00:00", "mid": m} for d, m in ok]
    hist.sort(key=lambda h: h["t"])
    path.write_text(json.dumps(hist, ensure_ascii=False, separators=(",", ":")))
    print("新增", len(ok), "筆；缺", len(miss), "筆", miss[:10], "；合計", len(hist), "筆")


if __name__ == "__main__":
    main()
