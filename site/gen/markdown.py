"""The small subset of Markdown the content files use, turned into HTML."""
import re
from html import escape

INLINE = re.compile(r"\*\*(.+?)\*\*|`(.+?)`|\[([^\]]+)\]\(([^)]+)\)")


def inline(text, resolve_link):
    def replace(match):
        bold, code, label, target = match.groups()
        if bold is not None:
            return f"<strong>{inline(bold, resolve_link)}</strong>"
        if code is not None:
            return f"<code>{escape(code, quote=False)}</code>"
        return f'<a href="{escape(resolve_link(target))}">{inline(label, resolve_link)}</a>'

    parts, position = [], 0
    for match in INLINE.finditer(text):
        parts.append(escape(text[position:match.start()], quote=False))
        parts.append(replace(match))
        position = match.end()
    parts.append(escape(text[position:], quote=False))
    return "".join(parts)


def plain(text):
    return INLINE.sub(lambda m: m.group(1) or m.group(2) or m.group(3), text)


def heading_id(text, used):
    base = re.sub(r"[^a-z0-9]+", "-", _ascii(plain(text).lower())).strip("-") or "section"
    candidate, count = base, 2
    while candidate in used:
        candidate, count = f"{base}-{count}", count + 1
    used.add(candidate)
    return candidate


def _ascii(text):
    table = str.maketrans("àâäçéèêëîïôöùûüÿœæ", "aaaceeeeiioouuuyoa")
    return text.translate(table)


def table(rows, resolve_link):
    cells = [[cell.strip() for cell in row.strip().strip("|").split("|")] for row in rows]
    head, body = cells[0], cells[2:]
    html = ['<div class="table" role="region" tabindex="0"><table><thead><tr>']
    html += [f'<th scope="col">{inline(cell, resolve_link)}</th>' for cell in head]
    html.append("</tr></thead><tbody>")
    for row in body:
        html.append("<tr>")
        html.append(f'<th scope="row">{inline(row[0], resolve_link)}</th>')
        html += [f"<td>{inline(cell, resolve_link)}</td>" for cell in row[1:]]
        html.append("</tr>")
    html.append("</tbody></table></div>")
    return "".join(html)


def render(source, resolve_link, expand_block=None):
    """Returns (html, questions). questions is the list of (question, answer text) marked with ??."""
    blocks = re.split(r"\n\s*\n", source.strip())
    html, questions, used = [], [], set()
    pending_question = None
    for block in blocks:
        lines = [line.rstrip() for line in block.strip().split("\n")]
        first = lines[0]
        if expand_block and first.startswith("{{") and first.endswith("}}") and len(lines) == 1:
            html.append(expand_block(first[2:-2]))
        elif first.startswith("### "):
            text = first[4:]
            html.append(f'<h3 id="{heading_id(text, used)}">{inline(text, resolve_link)}</h3>')
        elif first.startswith("## "):
            text = first[3:]
            html.append(f'<h2 id="{heading_id(text, used)}">{inline(text, resolve_link)}</h2>')
        elif first.startswith("?? "):
            pending_question = first[3:]
            html.append(f'<h3 class="question" id="{heading_id(pending_question, used)}">'
                        f"{inline(pending_question, resolve_link)}</h3>")
            if len(lines) > 1:
                answer = " ".join(lines[1:])
                html.append(f"<p>{inline(answer, resolve_link)}</p>")
                questions.append((plain(pending_question), plain(answer)))
                pending_question = None
            continue
        elif first.startswith("|") and len(lines) >= 3:
            html.append(table(lines, resolve_link))
        elif all(line.startswith("- ") for line in lines):
            items = "".join(f"<li>{inline(line[2:], resolve_link)}</li>" for line in lines)
            html.append(f"<ul>{items}</ul>")
        elif all(re.match(r"\d+\. ", line) for line in lines):
            items = "".join(f"<li>{inline(line.split('. ', 1)[1], resolve_link)}</li>" for line in lines)
            html.append(f"<ol>{items}</ol>")
        elif all(line.startswith(">") for line in lines):
            text = " ".join(line.lstrip("> ") for line in lines)
            html.append(f'<p class="note">{inline(text, resolve_link)}</p>')
        else:
            text = " ".join(lines)
            html.append(f"<p>{inline(text, resolve_link)}</p>")
            if pending_question:
                questions.append((plain(pending_question), plain(text)))
        pending_question = None
    return "\n".join(html), questions
