# Andrisani Servicios Sociales — website

Public site, served by GitHub Pages at `andrisani.com.ar` (see `CNAME`). It replaced the
old site in `AndrisaniSRL/website`, which stays up without the domain and with `noindex`.
Business rules, scope and open questions are kept in a private brief outside this repo.

## Edit and preview

The pages are generated: edit `tools/build.py`, never the `.html` files by hand.

```bash
python3 tools/build.py          # writes every page, sitemap.xml, robots.txt, llms.txt
python3 -m http.server 8765     # open http://localhost:8765/
```

Commit the generated files with the change to `tools/build.py`: GitHub Pages serves them as
they are. The CSS (`css/site.css`) and the behavior (`js/site.js`) are edited directly.

## Structure

- Plain HTML pages, one stylesheet, one ES module. Nothing to install.
- Page names match the old site (`acerca`, `servicios`, `sepelios`, `medicodomicilio`), so
  old links keep working. Other pages: `afiliate`, `empresas`, `contacto`,
  `preguntas-frecuentes`, `que-hacer-ante-un-fallecimiento`, `privacidad`,
  `arrepentimiento`, `404`.
- Fonts and images are self-hosted. Only OpenPanel loads from another host.

## Search

- Each page has its own title, description, canonical URL and JSON-LD. The business node
  (with both phone lines) is on every page; plan pages add `Service`, the FAQ page builds its
  `FAQPage` from the same list as the visible answers, and inner pages get breadcrumbs.
- `sitemap.xml` lists every page that `page()` writes without `robots`, with today's date.
- `llms.txt` describes the business for AI assistants.
- `media/og.jpg` (1200×630) is the preview image for WhatsApp and social links.

## Behavior

- WhatsApp number: the `WHATSAPP` constant in `js/site.js` and `WA` in `tools/build.py`.
- Phone lines: `CEL` (plans) and `TEL` (sepelios, 24 h) in `tools/build.py`. Every phone
  link says which line it is (`data-line`).
- Plan rules (A and C, up to 8 people, up to 75 years when joining): `choosePlans()` in
  `js/site.js`.
- Forms build a WhatsApp message; nothing is stored or sent to a server.

## Analytics (OpenPanel)

- Events: `click_whatsapp`, `click_tel`, `plan_view`, `signup_start`, `signup_submit`,
  `b2b_submit`. Each carries `page`; clicks also carry `place` (callbar, urgent, footer,
  header, hero, builder, content). No personal data in events.
- Staff: open any page once with `?notrack=1` so that browser is not counted
  (`?notrack=0` undoes it).
- Dashboards and charts live as code in `tools/openpanel/` (see its README).

## Before calling it finished

Have a lawyer review `privacidad.html` and `arrepentimiento.html` (marked as drafts in
`tools/build.py`), and answer the open questions in the brief.
