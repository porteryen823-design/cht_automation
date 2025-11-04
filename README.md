# CHT 行動寬頻號碼查詢自動化腳本

此專案使用 Python + Playwright 自動化中華電信 (CHT) BMS 系統的行動寬頻號碼查詢流程。

## 功能說明

腳本會自動執行以下步驟：
1. 開啟瀏覽器前往 CHT BMS 號碼查詢頁面
2. 點選「行動寬頻」連結
3. 從下拉選單中選擇「0919」作為查詢號碼前綴
4. 點擊查詢按鈕並顯示結果
5. 自動檢查總頁數並遍歷所有頁面
6. 從每頁的表格中提取所有可用門號
7. 將所有門號儲存至 "AAA0919.txt" 文字檔

## 環境需求

- Python 3.7+
- Playwright

## 安裝步驟

1. 安裝 Python 套件：
```bash
pip install playwright
```

2. 安裝 Playwright 瀏覽器：
```bash
playwright install
```

## 使用方法

直接執行 Python 腳本：
```bash
python cht_automation.py
```

腳本會自動開啟瀏覽器視窗並執行查詢流程。

## 注意事項

- 腳本預設使用有頭模式 (headless=False)，方便觀察執行過程
- 如果需要無頭模式執行，請修改腳本中的 `headless=False` 為 `headless=True`
- 此腳本僅用於查詢號碼可用性，不涉及任何登入或個人資料操作

## 檔案說明

- `cht_automation.py` - 主程式腳本
- `README.md` - 使用說明文件
- `AAA0919.txt` - 查詢結果門號清單（執行腳本後自動產生）

## 技術細節

- 使用 Playwright 的同步 API
- 自動處理頁面跳轉和元素等待
- 包含錯誤處理和資源清理