"""把 src/template.html 與函式庫組成單一 HTML。先執行 npm install --ignore-scripts,再執行 python build.py"""
import base64, json, pathlib, re

root = pathlib.Path(__file__).parent
mods = root / "node_modules"
html = (root / "src/template.html").read_text(encoding="utf-8")
for tag, f in [("PDFJS_WORKER", "pdfjs-dist/legacy/build/pdf.worker.min.js"),
               ("PDFJS", "pdfjs-dist/legacy/build/pdf.min.js"),
               ("PDFLIB", "pdf-lib/dist/pdf-lib.min.js")]:
    js = (mods / f).read_text(encoding="utf-8")
    js = re.sub(r"</(script)", r"<\\/\1", js, flags=re.I).replace("<!--", "<\\!--")
    js = re.sub(r"\n//# sourceMappingURL=\S+", "", js)
    html = html.replace("/*%s*/" % tag, js)
cmaps = {p.stem: base64.b64encode(p.read_bytes()).decode()
         for p in sorted((mods / "pdfjs-dist/cmaps").glob("*.bcmap"))
         if re.match(r"(UniCNS|UniGB|Adobe-CNS1|Adobe-GB1|ETen|ETenms|B5pc)-", p.stem)}
html = html.replace("/*CMAPS*/{}", json.dumps(cmaps))
notice = (root / "THIRD_PARTY_LICENSES.txt").read_text(encoding="utf-8").replace("--", "- -")
html = html.replace("<head>", "<head>\n<!--\n" + notice + "-->", 1)
(root / "電子發票整理工具.html").write_text(html, encoding="utf-8", newline="\n")
