# -*- coding: utf-8 -*-
"""生成 SEO 与 GitHub Pages 发布文件：分享图 / sitemap.xml / robots.txt / CNAME / .nojekyll

sitemap lastmod 取各页面文件的真实修改日期；robots 明确放行 assets、屏蔽工具与打包目录。
"""
import os
import datetime
try:
    import numpy as np
except ImportError:
    np = None
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = r"D:\项目管理文件夹\2026-11-08-11-48-17"
SITE = "https://gd.ippi.com.cn/"
TODAY = datetime.date.today().isoformat()

PAGES = [
    ("", "1.0", "daily"),
    ("website.html", "0.9", "weekly"),
    ("miniprogram.html", "0.9", "weekly"),
    ("cases.html", "0.9", "weekly"),
    ("service.html", "0.8", "weekly"),
    ("pricing.html", "0.9", "weekly"),
    ("contact.html", "0.7", "monthly"),
    ("sitemap.html", "0.4", "monthly"),
]
PAGES += [("article-ops-monthly-checklist.html", "0.6", "monthly"), ("article-franchise-site-consistency.html", "0.6", "monthly")]
PAGES += [("insights.html", "0.7", "weekly"), ("article-geo-search.html", "0.6", "monthly"), ("article-site-structure.html", "0.6", "monthly"), ("article-site-budget.html", "0.6", "monthly"), ("article-geo-shakeout.html", "0.6", "monthly"), ("article-ai-builder-boundary.html", "0.6", "monthly"), ("article-trust-by-numbers.html", "0.6", "monthly"), ("article-static-speed.html", "0.6", "monthly"), ("article-annual-package.html", "0.6", "monthly")]
PAGES += [("article-icp-filing.html", "0.6", "monthly"), ("article-site-migration.html", "0.6", "monthly")]
PAGES += [("article-site-images.html", "0.6", "monthly"), ("article-domain-hosting.html", "0.6", "monthly")]
PAGES += [("article-site-accessibility.html", "0.6", "monthly"), ("article-site-form-data.html", "0.6", "monthly")]
PAGES += [("article-crawl-checklist.html", "0.6", "monthly"), ("article-brand-domain.html", "0.6", "monthly")]
PAGES += [("article-ad-wording.html", "0.6", "monthly"), ("article-backup-restore.html", "0.6", "monthly")]
PAGES += [("article-faq-page.html", "0.6", "monthly"), ("article-miniprogram-qualification.html", "0.6", "monthly")]
PAGES += [("article-image-copyright.html", "0.6", "monthly"), ("article-dead-link-404.html", "0.6", "monthly")]
PAGES += [("article-https-certificate.html", "0.6", "monthly"), ("article-privacy-policy.html", "0.6", "monthly")]
PAGES += [("article-public-security-filing.html", "0.6", "monthly"), ("article-site-tampering.html", "0.6", "monthly")]
PAGES += [("article-product-page-detail.html", "0.6", "monthly"), ("article-entity-change.html", "0.6", "monthly")]
PAGES += [("article-ai-content-label.html", "0.6", "monthly"), ("article-price-transparency.html", "0.6", "monthly")]
PAGES += [("article-structured-data.html", "0.6", "monthly"), ("article-icp-license-filing.html", "0.6", "monthly")]
PAGES += [("article-mobile-first.html", "0.6", "monthly"), ("article-font-license.html", "0.6", "monthly")]
PAGES += [("article-mlps-baseline.html", "0.6", "monthly"), ("article-annual-report-consistency.html", "0.6", "monthly")]
PAGES += [("article-auto-renewal-notice.html", "0.6", "monthly"), ("article-business-entity-display.html", "0.6", "monthly")]
PAGES += [("article-third-party-code.html", "0.6", "monthly"), ("article-case-authorization.html", "0.6", "monthly")]
PAGES += [("article-popup-ad-compliance.html", "0.6", "monthly"), ("article-content-reprint.html", "0.6", "monthly")]
PAGES += [("article-site-claim-evidence.html", "0.6", "monthly"), ("article-ai-chat-widget.html", "0.6", "monthly")]
PAGES += [("article-meta-canonical.html", "0.6", "monthly"), ("article-service-delivery.html", "0.6", "monthly")]
PAGES += [("article-bilingual-site.html", "0.6", "monthly"), ("article-ops-handover.html", "0.6", "monthly")]
PAGES += [("article-campaign-page-archive.html", "0.6", "monthly"), ("article-site-comment-moderation.html", "0.6", "monthly")]
PAGES += [("article-keyword-layout.html", "0.6", "monthly"), ("article-share-card-og.html", "0.6", "monthly")]
PAGES += [("case-shanghui.html", "0.7", "monthly"), ("case-cailie.html", "0.7", "monthly"), ("case-baydea.html", "0.7", "monthly"), ("case-jianzhuo.html", "0.7", "monthly"), ("case-guanxiang.html", "0.7", "monthly"), ("case-niling.html", "0.7", "monthly"), ("case-leiyiming.html", "0.7", "monthly")]

FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"


def make_og_image():
    W, H = 1200, 630
    xx = np.linspace(0, 1, W)[None, :, None]
    yy = np.linspace(0, 1, H)[:, None, None]
    t = np.clip(0.72 * xx + 0.28 * yy, 0, 1)
    c1 = np.array([10, 55, 180], dtype=float)
    c2 = np.array([105, 70, 235], dtype=float)
    c3 = np.array([214, 30, 125], dtype=float)
    a = c1 + (c2 - c1) * np.clip(t / 0.55, 0, 1)
    b = c2 + (c3 - c2) * np.clip((t - 0.55) / 0.45, 0, 1)
    arr = np.where(t < 0.55, a, b).clip(0, 255).astype("uint8")
    img = Image.fromarray(arr, "RGB").convert("RGBA")

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((740, -200, 1340, 400), fill=(255, 255, 255, 52))
    gd.ellipse((-180, 340, 420, 900), fill=(80, 200, 255, 46))
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(90)))

    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle((70, 64, 1130, 566), radius=34, fill=(255, 255, 255, 240))
    img = Image.alpha_composite(img, card)

    d = ImageDraw.Draw(img)
    for r in (168, 124, 82):
        d.ellipse((962 - r, 300 - r, 962 + r, 300 + r), outline=(26, 107, 255, 34), width=3)

    logo = Image.open(os.path.join(ROOT, "assets", "img", "logo.png")).convert("RGBA")
    logo.thumbnail((96, 96), Image.LANCZOS)
    img.alpha_composite(logo, (112, 108))

    f1 = ImageFont.truetype(FONT_BOLD, 64)
    f2 = ImageFont.truetype(FONT_REG, 30)
    f3 = ImageFont.truetype(FONT_BOLD, 25)
    f4 = ImageFont.truetype(FONT_REG, 21)
    d.text((112, 232), "极站 GOSITE", font=f1, fill=(10, 30, 60, 255))
    d.text((112, 322), "纯静态官网 · 最快当天上线 · 全年代运营", font=f2, fill=(70, 95, 130, 255))
    d.line((112, 382, 1088, 382), fill=(220, 232, 250, 255), width=2)
    d.text((112, 408), "399 元/年 官网包年  ｜  设计满意再付款", font=f3, fill=(26, 107, 255, 255))
    d.text((112, 492), "gd.ippi.com.cn", font=f4, fill=(120, 140, 170, 255))

    out = os.path.join(ROOT, "assets", "img", "og-image.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print("og-image.png", img.size)


def write_text(name, content):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("written", name)


def file_lastmod(path):
    """按页面文件的真实修改日期写 lastmod；全站页脚同步后重跑生成器即为生成当天。"""
    p = os.path.join(ROOT, path or "index.html")
    if os.path.exists(p):
        return datetime.date.fromtimestamp(os.path.getmtime(p)).isoformat()
    return TODAY


def main():
    if np is not None:
        make_og_image()
    else:
        print("numpy unavailable; keep existing og-image.png")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, priority, freq in PAGES:
        lines.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod>"
                     "<changefreq>%s</changefreq><priority>%s</priority></url>"
                     % (SITE, path, file_lastmod(path), freq, priority))
    lines.append("</urlset>")
    write_text("sitemap.xml", "\n".join(lines) + "\n")

    # 显式放行通用爬虫、百度、谷歌抓取 /assets/；404.html 与站长验证文件不屏蔽
    agent_block = ("User-agent: %s\n"
                   "Allow: /\n"
                   "Allow: /assets/\n"
                   "Disallow: /tools/\n"
                   "Disallow: /dist/\n")
    robots = "\n".join(agent_block % ua for ua in ("*", "Baiduspider", "Googlebot"))
    robots += "\nSitemap: %ssitemap.xml\nHost: %s\n" % (SITE, SITE.rstrip("/"))
    write_text("robots.txt", robots)
    write_text("CNAME", "gd.ippi.com.cn\n")
    write_text(".nojekyll", "")


if __name__ == "__main__":
    main()
