"""
ClipDock core logic - pure Python, no Windows APIs, so it is easy to test anywhere.

* text transforms (UPPER, lower, Title, join lines ...)
* smart detection (URL / email / JSON / colour) and JSON helpers
* snippet variables ({date}, {time}, {clipboard} ...)
* hotkey parsing / formatting
* history + snippet merge (used for backup import and OneDrive-style sync)
* clipboard image (DIB) -> PNG + thumbnail, with no third-party packages
"""
import datetime
import getpass
import hashlib
import json
import re
import struct
import zlib

# --------------------------------------------------------------------------- text transforms


def t_trim(s):
    return "\n".join(line.strip() for line in s.strip().splitlines())


def t_upper(s):
    return s.upper()


def t_lower(s):
    return s.lower()


def t_title(s):
    return re.sub(r"[A-Za-z0-9']+", lambda m: m.group(0).capitalize(), s)


def t_oneline(s):
    return re.sub(r"\s+", " ", s).strip()


def t_noblank(s):
    return "\n".join(line for line in s.splitlines() if line.strip())


def t_spaces(s):
    return "\n".join(re.sub(r"[ \t]+", " ", line).strip() for line in s.splitlines())


# (menu label, function) - shown in the item menu as "Paste as ..."
TRANSFORMS = [
    ("Plain text (trimmed)", t_trim),
    ("UPPERCASE", t_upper),
    ("lowercase", t_lower),
    ("Title Case", t_title),
    ("Join into one line", t_oneline),
    ("Remove blank lines", t_noblank),
    ("Remove extra spaces", t_spaces),
]

# --------------------------------------------------------------------------- smart detection
URL_RE = re.compile(r"^(https?://|www\.)\S+$", re.I)
EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
COLOR_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def detect(text):
    """Return 'url' | 'email' | 'json' | 'color' | None for a copied text."""
    s = (text or "").strip()
    if not s or len(s) > 20000:
        return None
    if "\n" not in s:
        if URL_RE.match(s):
            return "url"
        if EMAIL_RE.match(s):
            return "email"
        if COLOR_RE.match(s):
            return "color"
    if s[0] in "{[" and s[-1] in "}]":
        try:
            json.loads(s)
            return "json"
        except ValueError:
            return None
    return None


def url_of(text):
    s = text.strip()
    return s if s.lower().startswith("http") else "https://" + s


def json_pretty(text):
    return json.dumps(json.loads(text), indent=2, ensure_ascii=False)


def json_minify(text):
    return json.dumps(json.loads(text), separators=(",", ":"), ensure_ascii=False)


# --------------------------------------------------------------------------- snippet variables
_VAR = re.compile(r"\{(date|time|datetime|day|month|year|weekday|clipboard|user)(?::([^}]*))?\}")
VARIABLES = ["{date}", "{time}", "{datetime}", "{weekday}", "{clipboard}", "{user}"]


def expand_snippet(text, clipboard="", now=None):
    """Replace {date}, {time}, {clipboard} ... in a snippet. {date:%d/%m/%Y} accepts a strftime format."""
    now = now or datetime.datetime.now()

    def rep(m):
        key, fmt = m.group(1), m.group(2)
        try:
            if key == "date":
                return now.strftime(fmt or "%Y-%m-%d")
            if key == "time":
                return now.strftime(fmt or "%H:%M")
            if key == "datetime":
                return now.strftime(fmt or "%Y-%m-%d %H:%M")
            if key == "day":
                return now.strftime("%d")
            if key == "month":
                return now.strftime("%B")
            if key == "year":
                return now.strftime("%Y")
            if key == "weekday":
                return now.strftime("%A")
            if key == "clipboard":
                return clipboard
            if key == "user":
                return getpass.getuser()
        except (ValueError, KeyError, OSError):
            return m.group(0)
        return m.group(0)

    return _VAR.sub(rep, text)


# --------------------------------------------------------------------------- hotkeys
MOD_ALT, MOD_CONTROL, MOD_SHIFT, MOD_WIN = 0x1, 0x2, 0x4, 0x8
_MOD_NAMES = {"alt": MOD_ALT, "ctrl": MOD_CONTROL, "control": MOD_CONTROL, "shift": MOD_SHIFT, "win": MOD_WIN}
_NAMED_VK = {
    "space": 0x20, "enter": 0x0D, "tab": 0x09, "backspace": 0x08, "insert": 0x2D, "delete": 0x2E,
    "home": 0x24, "end": 0x23, "pageup": 0x21, "pagedown": 0x22,
    "left": 0x25, "up": 0x26, "right": 0x27, "down": 0x28,
}
_VK_NAME = {v: k for k, v in _NAMED_VK.items()}
_KEYSYM_NAMES = {
    "space": "space", "Return": "enter", "Tab": "tab", "BackSpace": "backspace", "Insert": "insert",
    "Delete": "delete", "Home": "home", "End": "end", "Prior": "pageup", "Next": "pagedown",
    "Left": "left", "Up": "up", "Right": "right", "Down": "down",
}


def parse_hotkey(text):
    """'ctrl+alt+v' -> (modifiers, virtual-key) or None if it is not a valid combination."""
    mods, key = 0, None
    for part in (text or "").lower().replace(" ", "").split("+"):
        if not part:
            return None
        if part in _MOD_NAMES:
            mods |= _MOD_NAMES[part]
        elif key is None:
            key = part
        else:
            return None
    if key is None or mods == 0:
        return None
    if len(key) == 1 and (key.isalpha() or key.isdigit()):
        vk = ord(key.upper())
    elif re.fullmatch(r"f([1-9]|1[0-9]|2[0-4])", key):
        vk = 0x70 + int(key[1:]) - 1
    elif key in _NAMED_VK:
        vk = _NAMED_VK[key]
    else:
        return None
    return mods, vk


def format_hotkey(mods, vk):
    parts = []
    for name, bit in (("ctrl", MOD_CONTROL), ("alt", MOD_ALT), ("shift", MOD_SHIFT), ("win", MOD_WIN)):
        if mods & bit:
            parts.append(name)
    if 0x30 <= vk <= 0x39 or 0x41 <= vk <= 0x5A:
        parts.append(chr(vk).lower())
    elif 0x70 <= vk <= 0x87:
        parts.append(f"f{vk - 0x70 + 1}")
    else:
        parts.append(_VK_NAME.get(vk, f"vk{vk}"))
    return "+".join(parts)


def pretty_hotkey(text):
    return " + ".join(p.capitalize() if len(p) > 1 else p.upper() for p in (text or "").split("+"))


def keysym_to_keyname(keysym):
    """Tk keysym ('v', 'F5', 'Prior' ...) -> the key part of a hotkey string, or None if unsupported."""
    if keysym in _KEYSYM_NAMES:
        return _KEYSYM_NAMES[keysym]
    if len(keysym) == 1 and (keysym.isalpha() or keysym.isdigit()):
        return keysym.lower()
    if re.fullmatch(r"F([1-9]|1[0-9]|2[0-4])", keysym):
        return keysym.lower()
    return None


# --------------------------------------------------------------------------- history / snippets merge
def item_key(it):
    return it.get("k") or it.get("t", "")


def merge_items(local, remote):
    """Union of two histories. Returns (merged list newest-first, True if `local` changed)."""
    by = {item_key(i): dict(i) for i in local}
    changed = False
    for r in remote:
        if r.get("kind") == "image" or not r.get("t"):
            continue  # images live in files on one PC only
        k = item_key(r)
        if k in by:
            cur = by[k]
            if r.get("pin") and not cur.get("pin"):
                cur["pin"], changed = True, True
            if r.get("name") and not cur.get("name"):
                cur["name"], changed = r["name"], True
            if r.get("src") and not cur.get("src"):
                cur["src"], changed = r["src"], True
            if r.get("ts", 0) > cur.get("ts", 0):
                cur["ts"], changed = r["ts"], True
        else:
            by[k] = dict(r)
            changed = True
    merged = sorted(by.values(), key=lambda i: i.get("ts", 0), reverse=True)
    return merged, changed


def merge_snippets(local, remote):
    by = {s.get("id"): dict(s) for s in local}
    changed = False
    for r in remote:
        sid = r.get("id")
        if sid and sid not in by:
            by[sid] = dict(r)
            changed = True
    return list(by.values()), changed


# --------------------------------------------------------------------------- source app names
_FRIENDLY = {
    "chrome": "Chrome", "msedge": "Edge", "firefox": "Firefox", "brave": "Brave", "opera": "Opera",
    "code": "VS Code", "winword": "Word", "excel": "Excel", "powerpnt": "PowerPoint", "outlook": "Outlook",
    "onenote": "OneNote", "notepad": "Notepad", "notepad++": "Notepad++", "explorer": "Explorer",
    "teams": "Teams", "slack": "Slack", "discord": "Discord", "whatsapp": "WhatsApp", "telegram": "Telegram",
    "windowsterminal": "Terminal", "cmd": "Command Prompt", "powershell": "PowerShell",
    "pythonw": "Python", "python": "Python", "pycharm64": "PyCharm", "devenv": "Visual Studio",
    "acrord32": "Acrobat", "spotify": "Spotify", "mspaint": "Paint", "snippingtool": "Snipping Tool",
    "screenclippinghost": "Snipping Tool",
}


def friendly_source(exe):
    base = (exe or "").strip()
    if base.lower().endswith(".exe"):
        base = base[:-4]
    if not base:
        return ""
    return _FRIENDLY.get(base.lower(), base[:1].upper() + base[1:])


# --------------------------------------------------------------------------- images (DIB -> PNG)
MAX_PIXELS = 40_000_000


def short_hash(data):
    return hashlib.sha1(data).hexdigest()[:16]


def dib_to_rgb(dib):
    """Windows clipboard DIB (24 or 32 bit) -> (width, height, [RGB row bytes, top-down]) or None."""
    if len(dib) < 40:
        return None
    size, w, h, planes, bpp, comp, _img, _x, _y, clr_used, _clr_imp = struct.unpack_from("<IiiHHIIiiII", dib, 0)
    if size < 40 or w <= 0 or h == 0 or planes != 1 or bpp not in (24, 32) or comp not in (0, 3):
        return None
    top_down = h < 0
    h = abs(h)
    if w * h > MAX_PIXELS:
        return None
    off = size + (12 if (comp == 3 and size == 40) else 0) + clr_used * 4
    stride = ((w * bpp + 31) // 32) * 4
    if len(dib) < off + stride * h:
        return None
    rows = []
    for y in range(h):
        sy = y if top_down else h - 1 - y
        src = dib[off + sy * stride: off + sy * stride + stride]
        rgb = bytearray(w * 3)
        if bpp == 32:
            rgb[0::3], rgb[1::3], rgb[2::3] = src[2:w * 4:4], src[1:w * 4:4], src[0:w * 4:4]
        else:
            rgb[0::3], rgb[1::3], rgb[2::3] = src[2:w * 3:3], src[1:w * 3:3], src[0:w * 3:3]
        rows.append(bytes(rgb))
    return w, h, rows


def png_from_rows(w, h, rows):
    raw = b"".join(b"\x00" + r for r in rows)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 3))
            + chunk(b"IEND", b""))


def thumb_rows(w, h, rows, max_w=240, max_h=120):
    scale = max(w / max_w, h / max_h, 1.0)
    tw, th = max(1, int(w / scale)), max(1, int(h / scale))
    xs = [min(w - 1, int(x * w / tw)) * 3 for x in range(tw)]
    out = []
    for ty in range(th):
        src = rows[min(h - 1, int(ty * h / th))]
        row = bytearray(tw * 3)
        for tx, sx in enumerate(xs):
            row[tx * 3:tx * 3 + 3] = src[sx:sx + 3]
        out.append(bytes(row))
    return tw, th, out


def image_assets(dib):
    """DIB bytes -> dict(w, h, png, thumb) with PNG data for the full image and a small thumbnail, or None."""
    parsed = dib_to_rgb(dib)
    if not parsed:
        return None
    w, h, rows = parsed
    tw, th, trows = thumb_rows(w, h, rows)
    return {"w": w, "h": h, "png": png_from_rows(w, h, rows), "thumb": png_from_rows(tw, th, trows)}


# --------------------------------------------------------------------------- export (CSV / TXT / XLSX / DOCX)
def export_rows(items, kind):
    """Items (history/pinned/stack entries, or snippets) -> rows of plain strings for a table export.
    `kind` is 'items' or 'snippets'. Returns (header, rows)."""
    if kind == "snippets":
        header = ["Name", "Folder", "Text"]
        rows = [[s.get("name", ""), s.get("tag", ""), s.get("text", "")] for s in items]
        return header, rows
    header = ["Name", "Text", "Type", "Source app", "Copied"]
    rows = []
    for i in items:
        kind_i = i.get("kind", "text")
        text = {"image": f"[Image {i.get('w', '?')}\u00D7{i.get('h', '?')}]",
                "files": "\n".join(i.get("files", [])) or i.get("t", "")}.get(kind_i, i.get("t", ""))
        when = datetime.datetime.fromtimestamp(i.get("ts", 0)).strftime("%Y-%m-%d %H:%M") if i.get("ts") else ""
        rows.append([i.get("name", ""), text, kind_i, i.get("src", ""), when])
    return header, rows


def export_csv(header, rows):
    import csv
    import io
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8-sig")  # BOM so Excel opens UTF-8 text correctly


def export_txt(header, rows):
    lines = []
    for row in rows:
        title = row[0] or "(untitled)"
        lines.append(f"=== {title} ===")
        for label, val in zip(header[1:], row[1:]):
            if val:
                lines.append(f"{label}: {val}")
        lines.append("")
    return "\r\n".join(lines).encode("utf-8")


def _xml_escape(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def export_xlsx(header, rows):
    """A minimal, dependency-free .xlsx: one sheet, inline strings (no sharedStrings.xml needed)."""
    def col_letter(n):
        s = ""
        n += 1
        while n:
            n, r = divmod(n - 1, 26)
            s = chr(65 + r) + s
        return s

    def cell_xml(col, row_i, value):
        text = "" if value is None else str(value)
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        return (f'<c r="{col_letter(col)}{row_i}" t="inlineStr"><is><t xml:space="preserve">'
                f'{_xml_escape(text)}</t></is></c>')

    all_rows = [header] + [[("" if v is None else v) for v in r] for r in rows]
    sheet_rows = []
    for ri, row in enumerate(all_rows, start=1):
        cells = "".join(cell_xml(ci, ri, v) for ci, v in enumerate(row))
        sheet_rows.append(f'<row r="{ri}">{cells}</row>')
    ncols = max((len(r) for r in all_rows), default=1) or 1
    dim = f"A1:{col_letter(ncols - 1)}{max(1, len(all_rows))}"

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.'
        'spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.'
        'spreadsheetml.worksheet+xml"/>'
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.'
        'spreadsheetml.styles+xml"/></Types>')
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'officeDocument" Target="xl/workbook.xml"/></Relationships>')
    wb_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'worksheet" Target="worksheets/sheet1.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'styles" Target="styles.xml"/></Relationships>')
    workbook = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets><sheet name="ClipDock" sheetId="1" r:id="rId1"/></sheets></workbook>')
    styles = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font>'
        '<font><sz val="11"/><name val="Calibri"/><b/></font></fonts>'
        '<fills count="1"><fill><patternFill patternType="none"/></fill></fills>'
        '<borders count="1"><border/></borders>'
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0"/></cellStyleXfs>'
        '<cellXfs count="2"><xf numFmtId="0" fontId="0" xfId="0"/><xf numFmtId="0" fontId="1" xfId="0"/>'
        '</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
        '</styleSheet>')
    sheet = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<dimension ref="{dim}"/><sheetData>' + "".join(sheet_rows) + '</sheetData>'
        '<cols><col min="1" max="6" width="28" customWidth="1"/></cols></worksheet>')

    import io
    import zipfile as _zip
    buf = io.BytesIO()
    with _zip.ZipFile(buf, "w", _zip.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("xl/workbook.xml", workbook)
        z.writestr("xl/_rels/workbook.xml.rels", wb_rels)
        z.writestr("xl/styles.xml", styles)
        z.writestr("xl/worksheets/sheet1.xml", sheet)
    return buf.getvalue()


def export_docx(title, header, rows):
    """A minimal, dependency-free .docx: a title and one table."""
    def p(text, bold=False):
        run = f'<w:r>{"<w:rPr><w:b/></w:rPr>" if bold else ""}<w:t xml:space="preserve">{_xml_escape(text)}</w:t></w:r>'
        return f"<w:p>{run}</w:p>"

    def tc(text, bold=False):
        return f'<w:tc><w:tcPr><w:tcW w:w="2400" w:type="dxa"/></w:tcPr>{p(text, bold)}</w:tc>'

    def tr(cells, bold=False):
        return "<w:tr>" + "".join(tc(c, bold) for c in cells) + "</w:tr>"

    body = [p(title, bold=True), p("")]
    table_rows = [tr(header, bold=True)] + [tr([str(v) for v in row]) for row in rows]
    table = ('<w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/>'
             '<w:tblBorders>' + "".join(
                 f'<w:{side} w:val="single" w:sz="4" w:space="0" w:color="auto"/>'
                 for side in ("top", "left", "bottom", "right", "insideH", "insideV")) +
             '</w:tblBorders></w:tblPr>' + "".join(table_rows) + '</w:tbl>')
    document = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>' + "".join(body) + table + '<w:sectPr/></w:body></w:document>')

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.'
        'wordprocessingml.document.main+xml"/></Types>')
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
        'officeDocument" Target="word/document.xml"/></Relationships>')

    import io
    import zipfile as _zip
    buf = io.BytesIO()
    with _zip.ZipFile(buf, "w", _zip.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document)
    return buf.getvalue()


EXPORT_FORMATS = [("CSV (Excel, Sheets)", "csv"), ("Excel workbook (.xlsx)", "xlsx"),
                  ("Word document (.docx)", "docx"), ("Plain text (.txt)", "txt")]


def export_bytes(fmt, title, items, kind="items"):
    """fmt in 'csv'|'xlsx'|'docx'|'txt' -> (filename, bytes)."""
    header, rows = export_rows(items, kind)
    safe = re.sub(r'[\\/:*?"<>|]', "_", title).strip() or "ClipDock-export"
    if fmt == "csv":
        return safe + ".csv", export_csv(header, rows)
    if fmt == "xlsx":
        return safe + ".xlsx", export_xlsx(header, rows)
    if fmt == "docx":
        return safe + ".docx", export_docx(title, header, rows)
    return safe + ".txt", export_txt(header, rows)


# --------------------------------------------------------------------------- lightweight source obfuscation
# Not real cryptographic security (Python must read the plain source to run it) - this only stops a casual
# "open in Notepad and copy the code" look, by keeping the shipped .py files out of plain sight. The key lives
# in the small loader stub that is regenerated for every release.
def _keystream(key, n):
    out = bytearray()
    counter = 0
    while len(out) < n:
        out += hashlib.sha256(key + counter.to_bytes(4, "big")).digest()
        counter += 1
    return bytes(out[:n])


def xor_crypt(data, key):
    """Symmetric: the same call encrypts and decrypts (XOR with a SHA-256 keystream)."""
    ks = _keystream(key, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))
