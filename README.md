# 電子發票整理工具

把資料夾裡的電子發票證明聯 PDF,裁出發票本體,排成 **A4 一頁 6 張**的 PDF 供列印。
單一網頁檔,離線可用,發票只在你的電腦上處理,不會上傳。

## 線上使用

直接開啟 https://alanahsieh0826-code.github.io/e-invoice-6up/ 即可,發票一樣只在你的瀏覽器裡處理。

## 離線使用

1. 下載 [`電子發票整理工具.html`](./電子發票整理工具.html)(開啟檔案頁面後按右上角的下載按鈕)。
2. 用 Edge 或 Chrome 雙擊開啟。
3. 按「① 選擇發票資料夾」(OneDrive 資料夾需已同步到本機)。
4. 勾選要列印的發票,按「② 產生 PDF」,再按「③ 下載 PDF」。
5. 列印時紙張選 A4,縮放選 100%。

## 功能

- 自動偵測發票框,略過頁面其他位置的頁尾文字
- 依發票日期、號碼或檔名排序
- 重複的發票號碼自動取消勾選
- 顯示張數、頁數與總金額

## 限制

目前只用 ezPay 平台開立的發票版型測試過。其他版型請先檢查預覽。

## 自行建置

需要 Node.js 與 Python:

```
npm install --ignore-scripts
python build.py
```

第三方函式庫的授權見 [THIRD_PARTY_LICENSES.txt](./THIRD_PARTY_LICENSES.txt)。
