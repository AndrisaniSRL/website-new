# Andrisani Servicios Sociales — new website

Rebuild of the public site (`andrisani.com.ar`). It replaces the Nucleus export in
`AndrisaniSRL/website` once approved. Business rules, scope and open questions are kept
in a private brief outside this repo.

## Preview

```bash
python3 -m http.server 8765
# open http://localhost:8765/
```

## Structure

- Plain HTML pages, one stylesheet (`css/site.css`), one ES module (`js/site.js`). No build step.
- Page names match the old site (`acerca`, `servicios`, `sepelios`, `medicodomicilio`), so
  old links keep working when this goes live. New pages: `afiliate`, `empresas`,
  `contacto`, `privacidad`, `arrepentimiento`, `404`.
- Header and footer are repeated in every page: a change there must be made in all pages.
- Fonts (Young Serif, Atkinson Hyperlegible Next) and images are self-hosted. Only OpenPanel
  loads from another host.

## Behavior

- WhatsApp number: the `WHATSAPP` constant at the top of `js/site.js`, and the `wa.me` links
  in the pages.
- Plan rules (A, B, C up to 75 years, D over 75, max 8 people): `choosePlans()` in
  `js/site.js`.
- Forms build a WhatsApp message; nothing is stored or sent to a server.
- OpenPanel events: `click_whatsapp`, `click_tel`, `plan_view`, `signup_start`,
  `signup_submit`, `b2b_submit`. No personal data in events.

## Going live

Copy the files over the old site in `AndrisaniSRL/website` (keep its `CNAME`), remove the
old Nucleus files (`css/appacf7.css`, `js/app3f1c.js`, old `fonts/`, old `media/`), and
push. Before that: answer the open questions in the brief and have a lawyer review
`privacidad.html` and `arrepentimiento.html` (marked as drafts).
