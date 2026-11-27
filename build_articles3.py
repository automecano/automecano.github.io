# -*- coding: utf-8 -*-
"""Ajoute 20 articles par catégorie (vague 3) et régénère les pages de catégorie."""
import os, importlib
import build_articles2 as ba2   # charge CATS, PAGE_HEAD, PAGE_FOOT, esc, slugify (sans rien générer)

ROOT = os.path.dirname(os.path.abspath(__file__))
b = ba2.b
esc, slugify, PAGE_HEAD, PAGE_FOOT, CATS = ba2.esc, ba2.slugify, ba2.PAGE_HEAD, ba2.PAGE_FOOT, ba2.CATS

ARTICLES3 = {}
for slug, _, _ in CATS:
    mod = importlib.import_module(f"art3_{slug}")
    mod4 = importlib.import_module(f"art4_{slug}")   # vague 4 : 20 articles de plus par catégorie
    ARTICLES3[slug] = mod.ARTICLES3 + mod4.ARTICLES4

def build():
    # garde-fou : pas de titre ou de slug en double
    seen = set()
    for lst in (b.ARTICLES, ba2.ARTICLES2, ARTICLES3):
        for cat, items in lst.items():
            for it in items:
                s = slugify(it[0])
                assert s not in seen, f"doublon : {it[0]}"
                seen.add(s)

    for slug, catname, icon in CATS:
        old_arts = b.ARTICLES[slug]
        mid_arts = ba2.ARTICLES2[slug]
        new_arts = ARTICLES3[slug]
        for (t, lvl, teaser, body) in new_arts:
            assert len(body) >= 2, t
        assert len(new_arts) == 40, (slug, len(new_arts))

        rows = []
        n = 1
        for (title, teaser, body) in old_arts:
            rows.append(f'''  <div class="article-link-row">
    <span class="article-num">{n:02d}</span>
    <div style="flex:1">
      <a href="../articles/{slugify(title)}.html">{esc(title)}</a>
      <p>{esc(teaser)}</p>
    </div>
  </div>''')
            n += 1
        for (title, level, teaser, body) in mid_arts + new_arts:
            badge = f'<span class="level-badge level-{level.lower()}">{level}</span>'
            rows.append(f'''  <div class="article-link-row">
    <span class="article-num">{n:02d}</span>
    <div style="flex:1">
      <a href="../articles/{slugify(title)}.html">{esc(title)}</a> {badge}
      <p>{esc(teaser)}</p>
    </div>
  </div>''')
            n += 1

        total = len(old_arts) + len(mid_arts) + len(new_arts)
        html_out = PAGE_HEAD.format(
            title=f"{catname}", desc=f"Tous les articles de la catégorie {catname} sur AutoMécano.",
            css_path="../", root="../"
        ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; {esc(catname)}</div>
<div class="article-list">
  <h1>{icon} {esc(catname)}</h1>
  <p class="cat-intro">{total} articles pour approfondir le sujet, des bases pour débutants aux techniques professionnelles.</p>
''' + "\n".join(rows) + "\n</div>" + PAGE_FOOT
        with open(os.path.join(ROOT, "categories", f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(html_out)

        start = len(old_arts) + len(mid_arts)
        for idx, (title, level, teaser, body) in enumerate(new_arts, start + 1):
            aslug = slugify(title)
            paragraphs = "\n".join(f"  <p>{esc(p)}</p>" for p in body)
            badge = f'<span class="level-badge level-{level.lower()}">{level}</span>'
            html_out = PAGE_HEAD.format(
                title=title, desc=teaser, css_path="../", root="../"
            ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; <a href="../categories/{slug}.html">{esc(catname)}</a></div>
<div class="article-body">
  <h1>{esc(title)}</h1>
  <p class="article-meta">{icon} {esc(catname)} · Article {idx}/{total} · {badge}</p>
{paragraphs}
</div>''' + PAGE_FOOT
            with open(os.path.join(ROOT, "articles", f"{aslug}.html"), "w", encoding="utf-8") as f:
                f.write(html_out)

    print("OK:", sum(len(v) for v in ARTICLES3.values()), "nouveaux articles ajoutés")

if __name__ == "__main__":
    build()
