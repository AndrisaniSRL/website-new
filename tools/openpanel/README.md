# OpenPanel dashboards

`dashboards.mjs` holds the website's OpenPanel dashboards and charts as code:
"Búsqueda y contactos" (search visits, contacts by page, origin and button,
calls by line) and "Afiliaciones" (signup requests and funnels).
OpenPanel's API can't create dashboards, so the script prints SQL for the
self-hosted OpenPanel Postgres (service `op-db`, the same instance as HolyCRM's).

The SQL finds the project and organization from the site's client id, so the
script holds no internal ids. If that client doesn't exist, it writes nothing.

To add or change a chart, edit the `reports` list. Give a new chart a new
fixed id (`cat /proc/sys/kernel/random/uuid`). Charts made in the OpenPanel UI
are left alone. A chart this script wrote and then changed in the UI is
overwritten by the next run.

Preview (writes nothing, lists what would change):

    node tools/openpanel/dashboards.mjs --dry-run | ssh SERVER 'cd ~/docker/openpanel/self-hosting && docker compose exec -T op-db psql -U postgres -d postgres'

Apply: the same without `--dry-run`. Running it again changes nothing.

If an OpenPanel update changes the tables, psql stops at the first error and
the transaction writes nothing.
