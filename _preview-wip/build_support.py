#!/usr/bin/env python3
"""Generates the static CS/EN support sites, one per app, into <outdir>/<app-slug>/."""
import sys, pathlib, shutil, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1])
MAIN = "https://mazlusek.com"
GITHUB = "https://github.com/JanDamek"

APPS = {
    "knihajizd": dict(repo="kniha-jizd-podpora", email="podpora-kniha-jizd@mazlusek.com", name={"cs": "Kniha jízd", "en": "Logbook (Kniha jízd)"}),
    "osvc": dict(repo="kalkulacka-osvc-podpora", email="podpora-evidence-podnikatele@mazlusek.com", name={"cs": "Evidence podnikatele", "en": "Evidence podnikatele"}),
    "zdravi": dict(repo="kalkulacka-zdravi-podpora", email="podpora-kalkulacka-zdravi@mazlusek.com", name={"cs": "Kalkulačka zdraví", "en": "Health Calculator (Kalkulačka zdraví)"},
                   linux=dict(version="0.1.14", file="kalkulackazdravi_0.1.14_amd64.deb",
                              sha256="98786f9d3e085c916c1b105900fbadd6bf3f2a3c8660e6fcc114be275e48a17e"),
                   macos=dict(version="0.1.17", tag="v0.1.17-macos",
                              builds=(dict(key="arm", file="KalkulackaZdravi-0.1.17-arm64.dmg",
                                           sha256="365e032f4a4a53ac4a1500e2bdeb6a348655beef700510036e43276c75749822"),
                                      dict(key="intel", file="KalkulackaZdravi-0.1.17-x86_64.dmg",
                                           sha256="7fb8de4944232a73bac50ce4310599208789efe5d67b27a5d81dbde3a2fbd562")))),
}

T = {
    "cs": dict(other="English", other_lang="en", h1="Podpora aplikace {n}", sub="Hlášení chyb, dotazy a návody k aplikaci.",
               desc="Podpora aplikace {n} od Mazlušek s.r.o.: hlášení chyb, dotazy a wiki.",
               dl="Verze pro Linux", dlp="Verze {v} pro počítače s Debianem nebo Ubuntu (64bit).", dlb="Stáhnout pro Linux (Debian/Ubuntu, 64bit)", dlr="Stránka vydání",
               mdl="Verze pro macOS", mdp="Verze {v} pro macOS, podepsaná a notarizovaná (Developer ID), bez reklam.",
               mdb=dict(arm="Stáhnout pro Mac s Apple Silicon", intel="Stáhnout pro Mac s procesorem Intel"),
               c1="Nahlásit chybu nebo dotaz", p1="Založte nové téma v issue trackeru. Potřebujete k tomu účet na GitHubu.", b1="Otevřít issue tracker",
               c2="Wiki", p2="Návody a odpovědi na časté dotazy.", b2="Otevřít wiki",
               c3="E-mail", p3="Bez účtu na GitHubu nám napište e-mailem.",
               note="Do hlášení prosím nevkládejte osobní ani citlivé údaje – issue tracker je veřejný.",
               main="Web společnosti", skip="Přeskočit na obsah", foot="© Mazlušek s.r.o. Všechna práva vyhrazena.", priv="Ochrana soukromí", og="cs_CZ",
               reg="Mazlušek s.r.o., sídlo Vršovců 2120/1a, 709 00 Ostrava, IČO 07656980. Zapsána v obchodním rejstříku vedeném Krajským soudem v Ostravě, sp. zn. C 76691."),
    "en": dict(other="Čeština", other_lang="cs", h1="{n} support", sub="Bug reports, questions and guides for the app.",
               desc="Support for {n} by Mazlušek s.r.o.: bug reports, questions and wiki.",
               dl="Linux version", dlp="Version {v} for computers running Debian or Ubuntu (64-bit).", dlb="Download for Linux (Debian/Ubuntu, 64-bit)", dlr="Release page",
               mdl="macOS version", mdp="Version {v} for macOS, signed and notarized (Developer ID), no ads.",
               mdb=dict(arm="Download for Apple Silicon Macs", intel="Download for Intel Macs"),
               c1="Report a bug or ask a question", p1="Open a new topic in the issue tracker. A GitHub account is required.", b1="Open issue tracker",
               c2="Wiki", p2="Guides and answers to frequent questions.", b2="Open wiki",
               c3="E-mail", p3="No GitHub account? Write to us by e-mail.",
               note="Please do not include personal or sensitive data in reports – the issue tracker is public.",
               main="Company website", skip="Skip to content", foot="© Mazlušek s.r.o. All rights reserved.", priv="Privacy", og="en_US",
               reg="Mazlušek s.r.o., registered office Vršovců 2120/1a, 709 00 Ostrava, Czech Republic, Company ID 07656980. Registered in the Commercial Register kept by the Regional Court in Ostrava, file number C 76691."),
}

LOGO = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><symbol id="logo" viewBox="0 0 32 32">'
  '<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#8B5CF6"/></linearGradient></defs>'
  '<rect width="32" height="32" rx="8" fill="url(#lg)"/><path d="M7 23V9l9 9 9-9v14" fill="none" stroke="#0B1020" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></symbol></svg>')


def mail_link(email):
    """Keeps Cloudflare from replacing the address with a script-decoded placeholder."""
    return f'<!--email_off--><a href="mailto:{email}">{email}</a><!--/email_off-->'


def linux_download(app, t):
    """Offers the Linux package of apps that have a published desktop release."""
    release = app.get("linux")
    if not release:
        return ""
    base = f"{GITHUB}/{app['repo']}/releases"
    return (f'<div class="card"><h3>{t["dl"]}</h3><p>{t["dlp"].format(v=release["version"])}</p>'
            f'<p style="margin-top:1rem"><a class="btn btn-primary" href="{base}/download/v{release["version"]}/{release["file"]}" rel="noopener">{t["dlb"]}</a></p>'
            f'<p style="margin-top:1rem;overflow-wrap:anywhere">SHA-256: <code>{release["sha256"]}</code><br>'
            f'<a href="{base}/tag/v{release["version"]}" rel="noopener">{t["dlr"]}</a></p></div>')


def macos_download(app, t):
    """Offers the notarized macOS disk images, linked by tag because the latest release is the Linux one."""
    release = app.get("macos")
    if not release:
        return ""
    base = f"{GITHUB}/{app['repo']}/releases"
    builds = "".join(
        f'<p style="margin-top:1rem"><a class="btn btn-primary" href="{base}/download/{release["tag"]}/{b["file"]}" rel="noopener">{t["mdb"][b["key"]]}</a></p>'
        f'<p style="overflow-wrap:anywhere">SHA-256: <code>{b["sha256"]}</code></p>'
        for b in release["builds"])
    return (f'<div class="card"><h3>{t["mdl"]}</h3><p>{t["mdp"].format(v=release["version"])}</p>{builds}'
            f'<p style="margin-top:1rem"><a href="{base}/tag/{release["tag"]}" rel="noopener">{t["dlr"]}</a></p></div>')


def page(slug, lang):
    app, t = APPS[slug], T[lang]
    n = html.escape(app["name"][lang])
    base = f"https://{slug}.mazlusek.com"
    own, cs_url, en_url = (base + ("/" if lang == "cs" else "/en/")), base + "/", base + "/en/"
    other_href = "/en/" if lang == "cs" else "/"
    repo = f"{GITHUB}/{app['repo']}"
    priv = MAIN + ("/privacy/" if lang == "cs" else "/en/privacy/")
    title, desc = f"{t['h1'].format(n=n)} – Mazlušek s.r.o.", t["desc"].format(n=n)
    card = lambda h, p, b="": f'<div class="card"><h3>{h}</h3><p>{p}</p>{b}</div>'
    btn = lambda href, label: f'<p style="margin-top:1rem"><a class="btn btn-primary" href="{href}" rel="noopener">{label}</a></p>'
    cards = (linux_download(app, t) + macos_download(app, t) + card(t["c1"], t["p1"], btn(repo + "/issues", t["b1"])) + card(t["c2"], t["p2"], btn(repo + "/wiki", t["b2"]))
             + card(t["c3"], t["p3"], f'<p style="margin-top:1rem">{mail_link(app["email"])}</p>'))
    return (f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow">'
            f'<meta name="theme-color" content="#0B1020"><link rel="canonical" href="{own}">'
            f'<link rel="alternate" hreflang="cs" href="{cs_url}"><link rel="alternate" hreflang="en" href="{en_url}">'
            f'<link rel="alternate" hreflang="x-default" href="{cs_url}"><link rel="icon" href="/favicon.svg" type="image/svg+xml">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Mazlušek s.r.o.">'
            f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{own}"><meta property="og:locale" content="{t["og"]}"><meta name="twitter:card" content="summary">'
            f'<link rel="stylesheet" href="/style.css"><script src="/app.js"></script></head><body>{LOGO}'
            f'<a class="skip" href="#main">{t["skip"]}</a><header class="site-header"><div class="wrap bar">'
            f'<a class="logo" href="{MAIN}/"><svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><use href="#logo"/></svg>Mazlušek <span>s.r.o.</span></a>'
            f'<nav id="site-nav" class="site-nav" aria-label="Main"><a href="{MAIN}/">{t["main"]}</a>'
            f'<a class="lang" href="{other_href}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other"]}</a></nav></div></header>'
            f'<main id="main"><section class="page-hero"><div class="wrap"><h1>{t["h1"].format(n=n)}</h1><p class="sub">{t["sub"]}</p></div></section>'
            f'<section class="sec light"><div class="wrap"><div class="grid">{cards}</div><p class="muted" style="margin-top:1.5rem">{t["note"]}</p></div></section></main>'
            f'<footer class="site-footer"><div class="wrap"><p>{t["foot"]}</p><p class="muted">{t["reg"]}</p>'
            f'<p><a href="{priv}">{t["priv"]}</a> · {mail_link(app["email"])}</p></div></footer></body></html>\n')


def write(slug, rel, text):
    p = OUT / slug / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


for slug in APPS:
    for lang, rel in (("cs", "index.html"), ("en", "en/index.html")):
        write(slug, rel, page(slug, lang))
    for asset in ("style.css", "app.js", "favicon.svg"):
        shutil.copy(ROOT / asset, OUT / slug / asset)
    base = f"https://{slug}.mazlusek.com"
    write(slug, "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    write(slug, "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + f'<url><loc>{base}/</loc></url><url><loc>{base}/en/</loc></url></urlset>\n')
    write(slug, "404.html", page(slug, "cs").replace('content="index,follow"', 'content="noindex"'))
