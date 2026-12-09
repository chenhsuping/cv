"""把 陳緒平_CV.html 用 Edge 列印成 陳緒平_CV.pdf（版面樣式都寫在 HTML 的 <style> 裡），
並複製一份成 index.html 給 GitHub Pages（cv.hsuping.org）使用。
用法：python build_pdf.py
"""
import shutil
import subprocess
from pathlib import Path

CV = Path(__file__).resolve().parent.parent
SRC = CV / "陳緒平_CV.html"
OUT_PDF = CV / "陳緒平_CV.pdf"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def main():
    shutil.copyfile(SRC, CV / "index.html")
    before = OUT_PDF.stat().st_mtime if OUT_PDF.exists() else 0
    r = subprocess.run(
        [EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         "--virtual-time-budget=8000", f"--print-to-pdf={OUT_PDF}", SRC.as_uri()],
        capture_output=True, text=True, errors="replace",
    )
    if not OUT_PDF.exists() or OUT_PDF.stat().st_mtime == before:
        raise SystemExit("PDF 沒有更新：請先關閉正在開啟 陳緒平_CV.pdf 的程式再試一次。\n" + r.stderr[-300:])
    print(f"已輸出 {OUT_PDF}")


if __name__ == "__main__":
    main()
