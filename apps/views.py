"""HTML views for the local Python Masterclass workbench."""

from html import escape

from apps.catalog import CHAPTERS, GROUPS, LABS, default_fields, title


def link(number):
    return f"/chapter/{number:02d}"


def navigation(active):
    groups = []
    for first, last, name in GROUPS:
        items = []
        for n in range(first, last + 1):
            current = ' aria-current="page"' if n == active else ""
            items.append(f'<li><a href="{link(n)}"{current}><span>{n:02d}</span>{escape(title(n))}</a></li>')
        groups.append(f"<h2>{escape(name)}</h2><ul>{''.join(items)}</ul>")
    return "".join(groups)


def document(page_title, body, active=None):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(page_title)} · Python Masterclass</title>
  <link rel="stylesheet" href="/style.css">
  <script src="/lab.js" defer></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <a href="/" class="wordmark"><span aria-hidden="true">LH</span> Lantern Hall</a>
    <a href="/" class="top-link">Chapter index</a>
  </header>
  <div class="layout">
    <details class="mobile-nav"><summary>Browse chapters</summary><nav aria-label="Chapters">{navigation(active)}</nav></details>
    <aside class="rail"><nav aria-label="Chapters">{navigation(active)}</nav></aside>
    <main id="main" class="main">{body}</main>
  </div>
</body>
</html>"""


def home():
    groups = []
    for first, last, name in GROUPS:
        cards = "".join(f'<a class="chapter-card" href="{link(n)}"><span class="hour">Hour {n:02d}</span>'
                        f'<strong>{escape(title(n))}</strong><span class="topic">{escape(LABS[n].topic)}'
                        '<span aria-hidden="true">↗</span></span></a>' for n in range(first, last + 1))
        groups.append(f'<section class="chapter-group"><h2>{name}</h2><div class="cards">{cards}</div></section>')
    return document("Chapter index", f"""
<section class="hero">
  <div>
    <p class="series">Farrukh Malik · 21 Hour Mastery Series</p>
    <h1>Python<br>Masterclass</h1>
    <p>Learn Python by running the ticket desk at Lantern Hall. Predict what your code will do, try a change, and check the result.</p>
    <a class="button primary" href="/chapter/01">Start with Hour 01 <span aria-hidden="true">→</span></a>
  </div>
  <div class="hall" aria-hidden="true">
    <div class="stage">Lantern Hall</div>
    <div class="house">{'<span></span>' * 8}</div>
  </div>
</section>
{''.join(groups)}
""")


def control(field, value):
    key, value, label = escape(field.key), escape(value), escape(field.label)
    if field.options:
        options = []
        for option in field.options:
            selected = " selected" if option == value else ""
            options.append(f'<option value="{escape(option)}"{selected}>{escape(option)}</option>')
        html = f'<select id="f-{key}" name="{key}">{"".join(options)}</select>'
    elif field.multiline:
        html = f'<textarea id="f-{key}" name="{key}" rows="6" maxlength="9000" spellcheck="false">{value}</textarea>'
    else:
        html = f'<input id="f-{key}" name="{key}" value="{value}" maxlength="160" autocomplete="off">'
    expanded = " field-wide" if field.multiline else ""
    return f'<div class="field{expanded}"><label for="f-{key}">{label}</label>{html}</div>'


def source_view(number):
    folder = CHAPTERS / f"{number:02d}"
    preferred = LABS[number].source
    names = [preferred, *(p.name for p in sorted(folder.glob("*.py")) if p.name != preferred),
             "DEMO.txt", "PANELS.md"]
    choices, panels = [], []
    for i, name in enumerate(names):
        source = (folder / name).read_text(encoding="utf-8")
        choices.append(f'<option value="{i}">{escape(name)}</option>')
        hidden = ' hidden' if i else ''
        panels.append(f'<pre class="source" data-source="{i}" tabindex="0"{hidden}><code>{escape(source)}</code></pre>')
    return f"""<details class="panel source-panel">
<summary>Read the chapter source</summary>
<label for="source-picker">Chapter file</label>
<select id="source-picker">{''.join(choices)}</select>
{''.join(panels)}</details>"""


def chapter(number):
    lab = LABS[number]
    defaults = default_fields(number)
    fields = ''.join(control(field, defaults[field.key]) for field in lab.fields)
    previous = f'<a href="{link(number - 1)}">← Hour {number - 1:02d}</a>' if number > 1 else '<a href="/">← Chapter index</a>'
    next_page = f'<a href="{link(number + 1)}">Hour {number + 1:02d} →</a>' if number < 21 else '<a href="/">Chapter index →</a>'
    return document(title(number), f"""
<nav class="breadcrumb" aria-label="Location"><a href="/">Chapter index</a><span aria-hidden="true">/</span> Hour {number:02d}</nav>
<header class="lesson-heading">
  <p class="series">Hour {number:02d} · {escape(lab.topic)}</p>
  <h1>{escape(title(number))}</h1>
  <p>{escape(lab.explanation)}</p>
</header>
<div class="workbench">
  <section class="panel">
    <h2>Practice</h2>
    <form id="practice" data-chapter="{number}">
      <div class="fields">{fields}</div>
      <div class="prediction">
        <label for="prediction">Predict the result</label>
        <p id="prompt">{escape(lab.prediction)}</p>
        <input id="prediction" maxlength="100" aria-describedby="prompt" placeholder="Your prediction (optional)" autocomplete="off">
      </div>
      <div class="actions">
        <button class="button primary" type="submit">Run example <span aria-hidden="true">↗</span></button>
        <button class="button secondary" type="reset">Reset</button>
      </div>
      <noscript><p>Enable JavaScript to run this interactive exercise. The chapter source is available below.</p></noscript>
    </form>
  </section>
  <section class="panel output" aria-labelledby="result-title">
    <h2 id="result-title">Result</h2>
    <p id="status" role="status" aria-live="polite">Run the example to see what Python returns.</p>
    <div id="results"></div>
  </section>
</div>
{source_view(number)}
<nav class="steps" aria-label="Adjacent chapters">{previous}{next_page}</nav>
""", active=number)
