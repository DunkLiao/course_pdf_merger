import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import base64
import os
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pypdf import PdfWriter, PdfReader


# ---------- 核心功能 ----------
def webpage_to_pdf(url: str, output_path: str, log_func=print):
    """使用 headless Chrome 將網頁轉成 PDF"""
    log_func(f"開啟瀏覽器抓取網頁：{url}")
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1280,1696")

    driver = webdriver.Chrome(options=options)
    try:
        driver.get(url)
        driver.implicitly_wait(5)

        log_func("將網頁列印為 PDF...")
        print_options = {
            "landscape": False,
            "displayHeaderFooter": False,
            "printBackground": True,
            "preferCSSPageSize": True,
            "paperWidth": 8.27,
            "paperHeight": 11.69,
            "marginTop": 0.4,
            "marginBottom": 0.4,
            "marginLeft": 0.4,
            "marginRight": 0.4,
        }
        result = driver.execute_cdp_cmd("Page.printToPDF", print_options)
        pdf_bytes = base64.b64decode(result["data"])
        with open(output_path, "wb") as f:
            f.write(pdf_bytes)
        log_func(f"網頁 PDF 已建立：{output_path}")
    finally:
        driver.quit()


def merge_pdfs(pdf_paths: list, output_path: str, log_func=print):
    """依序合併多個 PDF"""
    log_func("開始合併 PDF...")
    writer = PdfWriter()
    for p in pdf_paths:
        log_func(f"   加入：{p}")
        reader = PdfReader(p)
        for page in reader.pages:
            writer.add_page(page)
    with open(output_path, "wb") as f:
        writer.write(f)
    log_func(f"合併完成：{output_path}")


# ---------- GUI ----------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("課程網頁 + 完課證書 PDF 合併工具")
        self.geometry("680x460")
        self.resizable(False, False)

        pad = {"padx": 10, "pady": 6}

        ttk.Label(self, text="1. 課程網址 (URL)：").grid(row=0, column=0, sticky="w", **pad)
        self.url_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.url_var, width=70).grid(
            row=1, column=0, columnspan=3, sticky="we", **pad
        )

        ttk.Label(self, text="2. 完課證書 PDF 路徑：").grid(row=2, column=0, sticky="w", **pad)
        self.cert_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.cert_var, width=55).grid(
            row=3, column=0, columnspan=2, sticky="we", **pad
        )
        ttk.Button(self, text="瀏覽...", command=self.choose_cert).grid(row=3, column=2, **pad)

        ttk.Label(self, text="3. 合併後輸出位置：").grid(row=4, column=0, sticky="w", **pad)
        self.output_var = tk.StringVar(value=str(Path.home() / "Desktop" / "merged_course.pdf"))
        ttk.Entry(self, textvariable=self.output_var, width=55).grid(
            row=5, column=0, columnspan=2, sticky="we", **pad
        )
        ttk.Button(self, text="另存為...", command=self.choose_output).grid(row=5, column=2, **pad)

        self.run_btn = ttk.Button(self, text="開始轉換並合併", command=self.run)
        self.run_btn.grid(row=6, column=0, columnspan=3, pady=12)

        ttk.Label(self, text="處理紀錄：").grid(row=7, column=0, sticky="w", **pad)
        self.log_box = tk.Text(self, height=10, width=80, state="disabled")
        self.log_box.grid(row=8, column=0, columnspan=3, padx=10, pady=4)

    def choose_cert(self):
        path = filedialog.askopenfilename(
            title="選擇完課證書 PDF",
            filetypes=[("PDF 檔案", "*.pdf")],
        )
        if path:
            self.cert_var.set(path)

    def choose_output(self):
        path = filedialog.asksaveasfilename(
            title="儲存合併後 PDF",
            defaultextension=".pdf",
            filetypes=[("PDF 檔案", "*.pdf")],
            initialfile="merged_course.pdf",
        )
        if path:
            self.output_var.set(path)

    def log(self, msg):
        self.log_box.configure(state="normal")
        self.log_box.insert("end", msg + "\n")
        self.log_box.see("end")
        self.log_box.configure(state="disabled")
        self.update_idletasks()

    def run(self):
        url = self.url_var.get().strip()
        cert = self.cert_var.get().strip()
        output = self.output_var.get().strip()

        if not url:
            messagebox.showerror("錯誤", "請輸入課程網址")
            return
        if not cert or not os.path.isfile(cert):
            messagebox.showerror("錯誤", "請選擇有效的完課證書 PDF")
            return
        if not output:
            messagebox.showerror("錯誤", "請選擇輸出位置")
            return

        self.run_btn.config(state="disabled")
        threading.Thread(target=self._do_work, args=(url, cert, output), daemon=True).start()

    def _do_work(self, url, cert, output):
        try:
            tmp_pdf = str(Path(output).with_name("_course_page_tmp.pdf"))
            webpage_to_pdf(url, tmp_pdf, self.log)

            # 證書在前、課程網頁在後
            merge_pdfs([cert, tmp_pdf], output, self.log)

            try:
                os.remove(tmp_pdf)
            except OSError:
                pass
            self.log("全部完成！(證書在前 / 課程在後)")
            messagebox.showinfo("完成", f"已合併完成：\n{output}")
        except Exception as e:
            self.log(f"發生錯誤：{e}")
            messagebox.showerror("錯誤", str(e))
        finally:
            self.run_btn.config(state="normal")


if __name__ == "__main__":
    App().mainloop()
