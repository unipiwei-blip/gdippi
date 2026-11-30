# -*- coding: utf-8 -*-
"""第十五轮：把「建站观察」栏目与 3 篇文章接入静态站生成器。"""
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "tools", "build_site.py")
SEO = os.path.join(ROOT, "tools", "build_seo.py")
VAL = os.path.join(ROOT, "tools", "validate.py")
CSS = os.path.join(ROOT, "assets", "css", "style.css")


def apply(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        if old not in s:
            raise SystemExit("未命中：%s ... [%s]" % (os.path.basename(path), old[:70]))
        s = s.replace(old, new, 1)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)
    print("patched", os.path.basename(path), len(pairs), "处")


# ---------------------------------------------------------------- build_site.py
BUILD_PAIRS = [
    # 1) 引入文章数据
    ("from case_details import CASE_DETAILS",
     "from case_details import CASE_DETAILS\nfrom site_articles import ARTICLES"),
    # 2) 主导航新增「建站观察」
    ('    ("联系我们", "contact.html", "contact"),\n]',
     '    ("联系我们", "contact.html", "contact"),\n    ("建站观察", "insights.html", "insights"),\n]'),
    # 3) head(): 文章页也按 article 处理（og + 摘要 + 面包屑）
    ('    is_case = page.startswith("case-")',
     '    is_case = page.startswith("case-")\n    is_article = page.startswith("article-")\n    is_post = is_case or is_article'),
    ('    if is_case:\n        crumbs.append({"@type": "ListItem", "position": 2, "name": "成功案例",\n                       "item": SITE_URL + "cases.html"})\n        crumbs.append({"@type": "ListItem", "position": 3,\n                       "name": next(c["name"] for c in CASES if c["stem"] == page) + " 设计讲解",\n                       "item": url})',
     '    if is_case:\n        crumbs.append({"@type": "ListItem", "position": 2, "name": "成功案例",\n                       "item": SITE_URL + "cases.html"})\n        crumbs.append({"@type": "ListItem", "position": 3,\n                       "name": next(c["name"] for c in CASES if c["stem"] == page) + " 设计讲解",\n                       "item": url})\n    elif is_article:\n        _a = next(a for a in ARTICLES if a["stem"] == page)\n        crumbs.append({"@type": "ListItem", "position": 2, "name": "建站观察",\n                       "item": SITE_URL + "insights.html"})\n        crumbs.append({"@type": "ListItem", "position": 3, "name": _a["title"], "item": url})'),
    ('    short_desc = share_summary(desc) if is_case else desc',
     '    short_desc = share_summary(desc) if is_post else desc'),
    ('    ogdesc = esc_short if is_case else desc',
     '    ogdesc = esc_short if is_post else desc'),
    ('             ogtype="article" if is_case else "website",',
     '             ogtype="article" if is_post else "website",'),
    # 4) 网站地图页：新增文章入口区块 + 更新文案
    ('"8 个栏目页", ""), ("7 个设计讲解", "pink"), ("XML 站点地图", "orange")],\n                      "SITE MAP")',
     '"9 个栏目页", ""), ("7 个设计讲解", "pink"), ("3 篇建站观察", "orange")],\n                      "SITE MAP")'),
    ('"极站 GOSITE 的栏目、服务与案例设计讲解集中在这里，共 15 个页面，方便快速查找。"',
     '"极站 GOSITE 的栏目、服务、案例设计讲解与建站观察文章集中在这里，共 19 个页面，方便快速查找。"'),
    ('        ("网站地图", "sitemap.html", "全站栏目与设计讲解索引", "grid"),\n    ]',
     '        ("网站地图", "sitemap.html", "全站栏目与设计讲解索引", "grid"),\n        ("建站观察", "insights.html", "SEO、GEO 与官网成本文章", "pen"),\n    ]'),
    ('sechead("SITE MAP / 栏目页面", \'八个栏目，<span class="grad">各有主题</span>\',\n                              "企业官网建设、商城小程序、案例、服务与价格资讯按主题分布。"), cells))',
     'sechead("SITE MAP / 栏目页面", \'九个栏目，<span class="grad">各有主题</span>\',\n                              "企业官网建设、商城小程序、案例、服务与建站观察文章按主题分布。"), cells))'),
    # 5) 在 p_sitemap 的「给搜索引擎的文件」之前插入文章卡片区块
    ('    b.append(\'\'\'<section class="section tight"><div class="container">\n<div class="mini-card glass reveal" style="text-align:center">\n<h4>给搜索引擎的文件</h4>',
     '''    post_cards = "".join(
        \'\'\'<a class="card glass reveal d%d" href="%s.html" style="display:block">
<div class="ico">%s</div><h3 class="h3">%s</h3><p>%s · 建站观察</p></a>\'\'\'
        % (i % 4, a["stem"], icon("pen"), a["title"], a["tag"])
        for i, a in enumerate(ARTICLES))
    post_cards += (\'\'\'<a class="card glass reveal" href="insights.html" style="display:block">
<div class="ico">%s</div><h3 class="h3">全部文章</h3><p>3 篇 SEO 与 GEO 观察</p></a>\'\'\' % icon("grid"))
    b.append(\'\'\'<section class="section tight"><div class="container">
%s
<div class="grid g4">%s</div>
</div></section>\'\'\' % (sechead("INSIGHTS / 建站观察", \'三篇文章，<span class="blue">有数据有分析</span>\',
                             "AI 搜索、官网结构与年度预算，围绕中小企业建站关切展开。"), post_cards))

    b.append(\'\'\'<section class="section tight"><div class="container">
<div class="mini-card glass reveal" style="text-align:center">
<h4>给搜索引擎的文件</h4>'''),
    # 6) 新增栏目页与详情页构建函数（插在 head_404 之前）
    ('def head_404():',
     '''def p_insights():
    b = []
    b.append(pagehero("建站观察", '建站这件事，<span class="blue">用数据说清楚</span>',
                      "围绕中小企业建站的真实关切，结合公开数据与趋势，梳理可落地的判断方法。",
                      [("3 篇文章", ""), ("SEO / GEO", "pink"), ("成本与结构", "orange")],
                      "INSIGHTS"))
    cells = "".join(\'\'\'<a class="card glass reveal d%d" href="%s.html" style="display:block">
<div class="ico">%s</div><h3 class="h3">%s</h3><p>%s</p>
<div class="case-foot"><span class="no">%s</span><span class="no">%s</span></div></a>\'\'\'
                    % (i % 3, a["stem"], icon("pen"), a["title"], a["tag"], a["date"], a["tag"])
                    for i, a in enumerate(ARTICLES))
    b.append(\'\'\'<section class="section tight"><div class="container">
%s
<div class="grid g3">%s</div>
</div></section>\'\'\' % (sechead("ARTICLES / 全部文章", '按主题，<span class="grad">逐篇阅读</span>',
                              "每篇配一张数据表与真实案例配图，手机端阅读友好。"), cells))
    b.append(cta_section())
    return "".join(b)


def p_article(a):
    b = []
    b.append(pagehero("建站观察", a["title"], a["lead"],
                      [(a["tag"], ""), (a["date"], "pink"), ("数据 + 分析", "orange")],
                      "INSIGHTS"))
    # 数据表
    th, td, rows = a["table"]
    headcells = "".join("<th>%s</th>" % x for x in (th, td))
    trs = "".join("<tr><td>%s</td><td>%s</td></tr>" % (x, y) for x, y in rows)
    b.append(\'\'\'<section class="section tight"><div class="container">
<div class="article-body reveal">
<p>%s</p>
<table class="data-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>
</div></div></section>\'\'\' % (a["lead"], headcells, trs))
    # 正文分节，配图穿插
    imgs = list(a["imgs"])
    for i, (h2, para) in enumerate(a["sections"]):
        fig = ""
        if imgs and i in (0, len(a["sections"]) - 1):
            src, alt = imgs.pop(0)
            fig = (\'<figure class="article-figure"><img src="%s" alt="%s" loading="eager">\'
                   \'<figcaption>%s</figcaption></figure>\' % (src, alt, alt))
        b.append(\'\'\'<section class="section tight"><div class="container">
<div class="article-body reveal">
<h3>%s</h3><p>%s</p>%s
</div></div></section>\'\'\' % (h2, para, fig))
    # 结语
    b.append(\'\'\'<section class="section tight"><div class="container">
<div class="article-body article-end reveal"><p>%s</p></div>
</div></section>\'\'\' % a["ending"])
    # 相关阅读
    others = [x for x in ARTICLES if x["stem"] != a["stem"]]
    recs = "".join(\'\'\'<a class="card glass reveal d%d" href="%s.html" style="display:block">
<div class="ico">%s</div><h3 class="h3">%s</h3><p>%s</p></a>\'\'\'
                   % (i % 2, x["stem"], icon("pen"), x["title"], x["tag"])
                   for i, x in enumerate(others))
    b.append(\'\'\'<section class="section tight"><div class="container">
%s<div class="grid g2">%s</div>
</div></section>\'\'\' % (sechead("MORE / 相关阅读", '继续了解，<span class="blue">建站与优化</span>'), recs))
    b.append(cta_section())
    return "".join(b)


def head_404():'''),
    # 7) PAGES 注册：栏目页 + 3 篇文章页
    ('for _i, _c in enumerate(CASES):\n    PAGES.append((',
     '''PAGES.append((
    "insights.html", "建站观察｜SEO、GEO 与官网成本文章",
    "极站 GOSITE 建站观察：围绕中小企业官网建设与获客，结合公开数据梳理 AI 搜索与 GEO、官网结构优化、年度预算成本等话题，每篇附数据表与可执行建议。",
    "建站观察,SEO优化,GEO优化,AI搜索,官网结构,建站成本,网站代运营", "insights", p_insights))

for _a in ARTICLES:
    PAGES.append((
        _a["stem"] + ".html",
        _a["title"] + "｜建站观察",
        _a["desc"] + " 极站 GOSITE 建站观察系列。",
        _a["keywords"] + ",建站观察",
        _a["stem"],
        (lambda a=_a: p_article(a)),
    ))


for _i, _c in enumerate(CASES):
    PAGES.append(('''),
]

apply(BUILD, BUILD_PAIRS)

# ---------------------------------------------------------------- build_seo.py
SEO_PAIRS = [
    ('PAGES += [("case-shanghui.html"',
     'PAGES += [("insights.html", "0.7", "weekly"), ("article-geo-search.html", "0.6", "monthly"), ("article-site-structure.html", "0.6", "monthly"), ("article-site-budget.html", "0.6", "monthly")]\nPAGES += [("case-shanghui.html"'),
]
apply(SEO, SEO_PAIRS)

# ---------------------------------------------------------------- validate.py
VAL_PAIRS = [
    ('         "service.html", "pricing.html", "contact.html", "sitemap.html"]',
     '         "service.html", "pricing.html", "contact.html", "sitemap.html",\n         "insights.html", "article-geo-search.html", "article-site-structure.html", "article-site-budget.html"]'),
    ('    if len(links) != 7:\n        problems.append("%s: 主导航栏目数 %d（应为 7）" % (name, len(links)))',
     '    if len(links) != 8:\n        problems.append("%s: 主导航栏目数 %d（应为 8）" % (name, len(links)))'),
    ('    if name.startswith("case-"):\n        ogt = soup.find("meta", attrs={"property": "og:type"})',
     '    if name.startswith("case-") or name.startswith("article-"):\n        ogt = soup.find("meta", attrs={"property": "og:type"})'),
]
apply(VAL, VAL_PAIRS)

# ---------------------------------------------------------------- CSS
CSS_BLOCK = '''
/* 第十五轮：建站观察文章正文 —— 连续排版、标题与正文段首统一缩进 */
.article-body{max-width:860px;margin:0 auto;color:var(--ink);font-size:16px;line-height:1.9}
.article-body p{margin:0 0 18px;text-indent:2em;text-align:justify}
.article-body h2,.article-body h3,.article-body h4{font-size:20px;font-weight:800;margin:26px 0 14px;
  text-indent:2em;line-height:1.6;color:var(--ink);border-left:0}
.article-body h3{font-size:19px}
.article-body .data-table{width:100%;border-collapse:collapse;margin:14px 0 22px;font-size:14.5px;text-align:center}
.article-body .data-table th,.article-body .data-table td{border:1px solid rgba(120,150,210,.35);padding:10px 8px}
.article-body .data-table th{background:rgba(26,107,255,.10);font-weight:800;color:var(--blue)}
.article-body .data-table td{color:var(--muted)}
.article-figure{margin:22px auto;text-align:center}
.article-figure img{max-width:100%;height:auto;border-radius:14px;box-shadow:0 12px 40px rgba(16,42,92,.16)}
.article-figure figcaption{margin-top:8px;font-size:13px;color:var(--muted);text-align:center}
.article-end p{color:var(--muted)}
@media(max-width:640px){
  .article-body{font-size:15px}
  .article-body h2,.article-body h3{font-size:17px}
  .article-body .data-table{font-size:12.5px}
  .article-body .data-table th,.article-body .data-table td{padding:7px 4px}
}
'''
s = io.open(CSS, encoding="utf-8").read()
if ".article-body{" not in s:
    io.open(CSS, "a", encoding="utf-8", newline="\n").write(CSS_BLOCK)
    print("patched style.css 文章样式")
else:
    print("style.css 文章样式已存在")
