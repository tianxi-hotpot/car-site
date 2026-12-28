# 台灣車款比較

比較台灣在售汽車、公路車、三鐵車與輪組的價格和性能。純靜態網頁，沒有建置步驟。

- `index.html`：網頁本體
- `data/*.json`：網頁讀取的資料
- `build_data.py`、`trims_more.txt`、`bikes_src.py`：資料原始檔，修改後執行 `python3 build_data.py` 重新產生 `data/`

本機預覽：`python3 -m http.server`，再開 `http://localhost:8000`。直接雙擊 `index.html` 會讀不到資料。

價格為公開資料整理的參考價，各筆附來源連結，實際售價以原廠或車店為準。美元定價的含稅金額是估算，未含運費。
