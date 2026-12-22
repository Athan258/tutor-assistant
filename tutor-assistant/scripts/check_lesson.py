"""Read-only checks for the teacher PDF, student PDF and presentation."""
import argparse
import hashlib
import posixpath
import re
import sys
import unicodedata
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pdf_pages(path):
    from pypdf import PdfReader

    require(path.suffix.lower() == ".pdf", "文件扩展名应为 PDF")
    with path.open("rb") as fp:
        reader = PdfReader(fp, strict=False)
        require(not reader.is_encrypted or reader.decrypt(""), "PDF 需要密码")
        require(len(reader.pages), "没有可读页面")
        pages = []
        for num, page in enumerate(reader.pages, 1):
            require(page.mediabox.width > 0 and page.mediabox.height > 0, f"第 {num} 页尺寸无效")
            stream = page.get_contents()
            require(stream is not None and stream.get_data().strip(), f"第 {num} 页无绘制内容")
            pages.append(page.extract_text() or "")
        return pages


def text_of(xml):
    return "".join(n.text or "" for n in xml.iterfind(".//{*}t"))


def related(z, owner):
    folder, name = posixpath.split(owner)
    rels = posixpath.join(folder, "_rels", name + ".rels")
    if rels not in z.namelist():
        return {}
    links = {}
    for rel in ET.fromstring(z.read(rels)):
        if rel.get("TargetMode") == "External":
            continue
        target = posixpath.normpath(posixpath.join(folder, rel.attrib["Target"])).lstrip("/")
        links[rel.attrib["Id"]] = (rel.attrib["Type"].rsplit("/", 1)[-1], target)
    return links


def ppt_pages(path):
    require(path.suffix.lower() == ".pptx", "文件扩展名应为 PPTX")
    pages, no_notes = [], []
    with ZipFile(path) as z:
        require(z.testzip() is None, "PPTX 压缩包校验失败")
        ET.fromstring(z.read("[Content_Types].xml"))
        main = "ppt/presentation.xml"
        rels = related(z, main)
        ids = ET.fromstring(z.read(main)).findall("./{*}sldIdLst/{*}sldId")
        require(ids, "放映顺序中没有幻灯片")
        for num, item in enumerate(ids, 1):
            rid = next((v for k, v in item.attrib.items() if k.endswith("}id")), None)
            kind, src = rels.get(rid, ("", ""))
            require(kind == "slide", f"第 {num} 页的幻灯片引用无效")
            slide = ET.fromstring(z.read(src))
            require(slide.tag.endswith("}sld"), f"第 {num} 页不是幻灯片")
            pages.append(text_of(slide))
            notes = ""
            for kind, target in related(z, src).values():
                if kind in {"image", "notesSlide", "slideLayout", "chart"}:
                    require(target in z.namelist(), f"第 {num} 页缺失内部资源 {target}")
                if kind == "notesSlide":
                    notes = text_of(ET.fromstring(z.read(target))).strip()
            if not notes or notes.isdigit():
                no_notes.append(num)
    return pages, no_notes


def locations(label, pages):
    compact = [re.sub(r"\s+", "", unicodedata.normalize("NFKC", t)) for t in pages]
    def find(pattern):
        return [n for n, text in enumerate(compact, 1) if re.search(pattern, text)]
    tests = find("课堂检测|离堂[检测题]|随堂检测|离堂复测|当堂检测|课堂小测")
    extras = find("备用|拓展题|拓展挑战|机动题")
    print(f"{label}共 {len(pages)} 页。检测关键词页 {tests}。拓展关键词页 {extras}。")
    if not tests or not extras or tests[-1] >= extras[-1]:
        print("  请核对末尾是否先安排课堂检测，再附 1～2 道备用拓展。")
    unreadable = [n for n, text in enumerate(compact, 1) if not text]
    if unreadable:
        print(f"  请看渲染图，以下页未提取出文字 {unreadable}")
    if label == "学生版":
        flags = find("参考答案|答案解析|教师版|教师用|标准答案|正确答案|解题过程如下|完整解答")
        if flags:
            print(f"  请检查这些页是否给出了独立题答案或教师提示 {flags}")


def main():
    parser = argparse.ArgumentParser(description="只读检查两份 PDF 和一份 PPTX。不修改文件。")
    for key in ["teacher", "student", "slides"]:
        parser.add_argument("--" + key, required=True, type=Path)
    args = parser.parse_args()
    errors = []
    for label, path in [("教师版", args.teacher), ("学生版", args.student), ("演示课件", args.slides)]:
        try:
            require(path.is_file() and path.stat().st_size, "文件不存在或为空")
            if label == "演示课件":
                pages, no_notes = ppt_pages(path)
                if no_notes:
                    print(f"  演示课件未读到有效教师备注的页 {no_notes}")
            else:
                pages = pdf_pages(path)
            locations(label, pages)
        except ImportError:
            errors.append("请选用已有 pypdf 的 Python 运行环境。")
        except Exception as exc:
            errors.append(f"{label}（{path.name}）检查失败。{exc}")
    if not errors and args.teacher.stat().st_size == args.student.stat().st_size:
        def digest(path):
            with path.open("rb") as stream:
                return hashlib.file_digest(stream, "sha256").digest()
        if digest(args.teacher) == digest(args.student):
            errors.append("教师版与学生版文件完全相同，请检查是否误用了同一份文件。")
    if errors:
        for error in dict.fromkeys(errors):
            print(error, file=sys.stderr)
        return 1
    print("文件结构可读。关键词仅用于定位，仍需核对顺序、题量、答案、备注与渲染效果。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
