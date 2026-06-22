# 課程網頁與完課證書 PDF 合併工具

這是一個給一般使用者操作的桌面小工具。

你只要準備好：

1. 課程網頁的網址
2. 已下載好的完課證書 PDF
3. 想要儲存的新 PDF 檔名

程式就會自動把課程網頁轉成 PDF，並和完課證書合併成同一份檔案。

合併後的順序固定為：

```text
完課證書在前
課程網頁在後
```

---

## 這個工具可以做什麼？

- 把課程網頁存成 PDF。
- 選擇電腦裡已經下載好的完課證書 PDF。
- 把「完課證書」和「課程網頁」合併成一個 PDF。
- 用視窗介面操作，不需要輸入複雜指令。
- 處理過程會顯示在畫面下方，方便確認目前進度。

---

## 使用前需要準備

### 如果你使用已打包好的 exe

只需要確認電腦已安裝 Google Chrome。

程式會在背景使用 Chrome 開啟課程網頁，並把網頁列印成 PDF。

### 如果你要用 Python 執行

需要準備：

- Python 3.8 以上
- Google Chrome
- 專案需要的 Python 套件

安裝套件：

```bash
pip install -r requirements.txt
```

---

## 一般使用方式

### 方式一：使用 exe

如果已經打包完成，直接執行：

```text
dist\CoursePDFMerger.exe
```

雙擊後會開啟操作視窗。

### 方式二：使用 Python

在專案資料夾中執行：

```bash
python course_pdf_merger.py
```

---

## 操作步驟

1. 開啟程式。

2. 在「課程網址」欄位貼上課程網頁網址。

   例如：

   ```text
   https://example.com/course/123
   ```

3. 在「完課證書 PDF 路徑」按「瀏覽...」，選擇你的證書 PDF。

4. 在「合併後輸出位置」選擇新 PDF 要存在哪裡。

   如果沒有修改，預設會存到桌面，檔名是：

   ```text
   merged_course.pdf
   ```

5. 按下「開始轉換並合併」。

6. 等待處理完成。

7. 完成後，程式會跳出提示，並在指定位置產生合併好的 PDF。

---

## 常見問題

### 課程網頁需要登入才看得到，怎麼辦？

目前程式會用背景 Chrome 開啟網頁，但不會使用你平常 Chrome 的登入狀態。

如果課程網站需要登入，可能會出現轉出來的 PDF 不是課程內容，而是登入頁面。

這種情況需要修改程式，改成使用既有 Chrome 使用者資料，或改成非背景模式讓使用者先登入。

### PDF 內容不完整怎麼辦？

有些課程網頁會慢慢載入內容，程式可能太快列印，導致 PDF 少了一部分。

可以在程式中延長等待時間，或改成等待指定內容出現後再列印。

### 為什麼一定要安裝 Google Chrome？

因為程式是用 Chrome 把網頁轉成 PDF。

即使使用打包好的 exe，電腦仍然需要安裝 Chrome。

### 合併順序可以改嗎？

目前預設是：

```text
完課證書在前
課程網頁在後
```

如果要改成課程網頁在前，需要修改 `course_pdf_merger.py` 裡的合併順序。

---

## 打包成 Windows exe

如果你想把程式打包成可以雙擊執行的 Windows 程式，請在專案資料夾執行：

```bat
build.bat
```

完成後會產生：

```text
dist\CoursePDFMerger.exe
```

這個 exe 可以給沒有安裝 Python 的使用者使用。

注意：使用者電腦仍然需要安裝 Google Chrome。

---

## 專案檔案說明

```text
course_pdf_merger.py     主程式
build.bat                Windows 打包腳本
build.spec               PyInstaller 打包設定
requirements.txt         執行程式需要的套件
requirements-dev.txt     打包程式需要的套件
README.md                使用說明
LICENSE                  授權文件
```

---

## 授權

本專案使用 MIT License。
