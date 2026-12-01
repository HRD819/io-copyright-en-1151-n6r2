# 資訊組織｜1-06 英文版權頁

獨立靜態作業網頁，沿用 1-03 版權頁的版型。與視障生教材網站分開，學生頁面沒有連往其他課程網站的導覽。

## 學生頁面

- 標題：資訊組織｜1-06 英文版權頁。
- 唯一作業說明：**請依您座號的個位數字選擇對應號碼的圖片**。
- 首頁呈現編號 0–9 的十張英文版權頁縮圖；點選後在同一分頁開啟 Google Drive 的對應 PDF。
- 桌機五欄、平板三欄、手機兩欄。具備跳至圖片連結、明確的圖片與連結名稱、鍵盤焦點。
- 採 `noindex, nofollow` 與 `no-referrer`，不含追蹤或外部字型。

## 內容與圖片

- `content/gallery.json`：標題、作業說明、編號和 PDF Drive ID 的對應，以及版權頁所在的 PDF 頁數。
- `previews/`：頁面所用的小尺寸 JPG 縮圖，建置時複製到 `dist/assets/`。
- `converted-jpg/`：供教師使用的完整尺寸 JPG，本機保存，不上傳 GitHub。
- `.qa/source-pdf/`：轉檔時暫存的 PDF，不上傳 GitHub；轉檔完成後可刪除，日後重新轉檔須先從使用者提供的「英文版權頁」Google Drive 資料夾重新取得原檔。
- `scripts/make_previews.py`：從各 PDF 第 3 頁轉出 JPG。編號 1–6 的掃描跨兩頁，僅保留左側版權頁；其他編號保留整頁。原始 PDF 不會被修改。
- `scripts/build.mjs`：產生 `dist/`；請勿直接修改產物。

```powershell
python scripts/make_previews.py
npm run ci
npm run serve
```

`npm run ci` 檢查編號、十張縮圖、Drive 連結、唯一指定說明、`noindex` 和無其他網站導覽。原始 PDF 不包含在公開儲存庫；學生需要查看完整檔案時，使用 Drive 連結。

## 發布

使用獨立的 GitHub Pages 儲存庫。Push 時執行檢查；手動執行 `.github/workflows/pages.yml` 才部署。正式網址與驗證結果記於本機 `交接記錄檔.md`。
