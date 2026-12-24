#!/usr/bin/env node
// Writes the website's OpenPanel dashboards and charts as SQL for the self-hosted
// OpenPanel Postgres. OpenPanel's API has no endpoints for dashboards or
// reports, so this writes the rows the dashboard itself reads.
//
//   node tools/openpanel/dashboards.mjs            # SQL that applies the changes
//   node tools/openpanel/dashboards.mjs --dry-run  # same, then rolls back
//
// Pipe the output into psql on the server (see tools/openpanel/README.md).
// The project and organization come from the site's OpenPanel client id, so no
// internal ids live here. Every chart has a fixed id, so running it twice
// changes nothing. It only touches the dashboards and charts listed here;
// charts made in the UI stay. The row format follows OpenPanel's report schema
// (zChartEvent, zReportOptions), the same one HolyCRM's script was checked
// against on 2026-12-15. An OpenPanel update may change it: the SQL then fails
// and nothing is written.
//
// Events the site sends (js/site.js), each with properties.page (the path) and,
// for clicks, properties.place (callbar, urgent, footer, header, hero, builder,
// content): click_whatsapp, click_tel (properties.line: planes | sepelio),
// plan_view (properties.plan), signup_start (properties.from: builder | form),
// signup_submit (properties.plan), b2b_submit (properties.tipo).
// Staff stop being counted by opening any page once with ?notrack=1.

const dryRun = process.argv.includes("--dry-run");
const CLIENT_ID = "35a3f11d-e254-4820-8e27-907df3795585"; // public: it is in every page

const SEO = "busqueda-y-contactos";
const SIGNUP = "afiliaciones";
const dashboards = [
  { id: SEO, name: "Búsqueda y contactos" },
  { id: SIGNUP, name: "Afiliaciones" },
];

// One series: an event with its counting (segment) and filters.
const ev = (name, { segment = "event", filters = [], property } = {}) => ({
  name,
  segment,
  filters,
  ...(property ? { property } : {}),
});
const by = (...names) => names.map((name) => ({ name }));
const is = (name, ...value) => ({ name, operator: "is", value });
const contacts = () => [ev("click_whatsapp"), ev("click_tel")];

const reports = [
  // Búsqueda y contactos: are people finding us, and do they get in touch?
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a01",
    dashboardId: SEO,
    name: "Visitas desde buscadores", chartType: "linear", range: "3m", interval: "week",
    events: [ev("screen_view", { segment: "session", filters: [is("referrer_type", "search")] })],
    breakdowns: by("referrer_name"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a02",
    dashboardId: SEO,
    name: "Páginas vistas por quienes llegan de buscadores", chartType: "bar", range: "30d",
    events: [ev("screen_view", { segment: "session", filters: [is("referrer_type", "search")] })],
    breakdowns: by("path"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a03",
    dashboardId: SEO,
    name: "Visitas por origen", chartType: "linear", range: "3m", interval: "week",
    events: [ev("screen_view", { segment: "session" })],
    breakdowns: by("referrer_type"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a04",
    dashboardId: SEO,
    name: "Contactos (WhatsApp y llamadas) por origen", chartType: "bar", range: "3m",
    events: contacts(),
    breakdowns: by("referrer_type"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a05",
    dashboardId: SEO,
    name: "Contactos por página", chartType: "bar", range: "3m",
    events: contacts(),
    breakdowns: by("properties.page"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a06",
    dashboardId: SEO,
    name: "Contactos por lugar del botón", chartType: "bar", range: "3m",
    events: contacts(),
    breakdowns: by("properties.place"),
  },
  {
    // Calls to the sepelio line from plan pages may be people asking about plans.
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a07",
    dashboardId: SEO,
    name: "Llamadas por línea y página", chartType: "bar", range: "3m",
    events: [ev("click_tel")],
    breakdowns: by("properties.line", "properties.page"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a08",
    dashboardId: SEO,
    name: "Visitas desde asistentes de IA", chartType: "linear", range: "3m", interval: "week",
    events: [ev("screen_view", { segment: "session", filters: [is("referrer_type", "ai")] })],
    breakdowns: by("referrer_name"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a09",
    dashboardId: SEO,
    name: "Visitas por ciudad", chartType: "bar", range: "30d",
    events: [ev("screen_view", { segment: "session" })],
    breakdowns: by("city"),
  },

  // Afiliaciones: from interest to a sent request.
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a10",
    dashboardId: SIGNUP,
    name: "Pedidos de alta por semana", chartType: "linear", range: "3m", interval: "week",
    events: [ev("signup_submit")],
    breakdowns: by("properties.plan"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a11",
    dashboardId: SIGNUP,
    name: "Página de alta → pedido enviado", chartType: "funnel", range: "3m",
    events: [
      ev("screen_view", { filters: [is("path", "/afiliate.html", "/afiliate")] }),
      ev("signup_submit"),
    ],
    funnel: { funnelWindow: 24, funnelGroup: "session_id" },
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a12",
    dashboardId: SIGNUP,
    name: "Armá tu grupo → pedido enviado", chartType: "funnel", range: "3m",
    events: [
      ev("signup_start", { filters: [is("properties.from", "builder")] }),
      ev("signup_submit"),
    ],
    funnel: { funnelWindow: 24, funnelGroup: "session_id" },
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a13",
    dashboardId: SIGNUP,
    name: "Pedidos de alta por origen", chartType: "bar", range: "3m",
    events: [ev("signup_submit")],
    breakdowns: by("referrer_type"),
  },
  {
    id: "4b0f6a52-3c1e-4f0e-9a51-6c2d1e8b7a14",
    dashboardId: SIGNUP,
    name: "Consultas por convenio", chartType: "bar", range: "3m",
    events: [ev("b2b_submit")],
    breakdowns: by("properties.tipo"),
  },
];

// Short ids like the dashboard's own ("nNqv"), stable per chart and position.
function shortId(seed) {
  let h = 2166136261;
  for (const c of seed) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  const abc = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_";
  let out = "";
  for (let i = 0; i < 4; i++) out += abc[(h >>> (i * 6)) & 63];
  return out;
}

const q = (v) => (v == null ? "NULL" : `'${String(v).replace(/'/g, "''")}'`);
const json = (v) => `${q(JSON.stringify(v))}::jsonb`;
// psql variables set from the client row below.
const PROJECT = ":'project'";
const ORG = ":'org'";

function reportRow(r) {
  const events = r.events.map((e, i) => ({
    id: shortId(`${r.id}:e${i}`),
    type: "event",
    ...e,
    filters: e.filters.map((f, j) => ({ id: shortId(`${r.id}:e${i}:f${j}`), ...f })),
  }));
  const breakdowns = (r.breakdowns ?? []).map((b, i) => ({ id: shortId(`${r.id}:b${i}`), ...b }));
  const options = r.funnel ? { type: "funnel", ...r.funnel } : r.options ?? null;
  return {
    id: q(r.id),
    name: q(r.name),
    interval: `${q(r.interval ?? "day")}::"Interval"`,
    range: q(r.range),
    "chartType": `${q(r.chartType)}::"ChartType"`,
    metric: `${q(r.metric ?? "sum")}::"Metric"`,
    unit: q(r.unit),
    events: json(events),
    breakdowns: json(breakdowns),
    options: options ? json(options) : "NULL",
    "funnelWindow": r.funnel ? String(r.funnel.funnelWindow) : "NULL",
    "funnelGroup": q(r.funnel?.funnelGroup),
    criteria: q(r.options?.criteria),
    "projectId": PROJECT,
    "dashboardId": q(r.dashboardId),
  };
}

const out = [];
out.push(
  "\\set ON_ERROR_STOP on",
  `SELECT "projectId" AS project, "organizationId" AS org FROM clients WHERE id = ${q(CLIENT_ID)} \\gset`,
  "\\if :{?project}",
  "\\else",
  "\\echo 'No OpenPanel client with the website client id: nothing written.'",
  "\\quit",
  "\\endif",
  "BEGIN;",
);
for (const d of dashboards) {
  out.push(
    `INSERT INTO dashboards (id, name, "projectId", "organizationId") VALUES (${q(d.id)}, ${q(d.name)}, ${PROJECT}, ${ORG})` +
      ` ON CONFLICT (id) DO UPDATE SET name = EXCLUDED.name, "updatedAt" = CURRENT_TIMESTAMP` +
      ` WHERE dashboards.name IS DISTINCT FROM EXCLUDED.name;`,
  );
}
for (const r of reports) {
  const row = reportRow(r);
  const cols = Object.keys(row);
  const quoted = cols.map((c) => `"${c}"`);
  const changed = cols.filter((c) => c !== "id").map((c) => `reports."${c}" IS DISTINCT FROM EXCLUDED."${c}"`);
  out.push(
    `INSERT INTO reports (${quoted.join(", ")}) VALUES (${cols.map((c) => row[c]).join(", ")})` +
      ` ON CONFLICT (id) DO UPDATE SET ${quoted.filter((c) => c !== '"id"').map((c) => `${c} = EXCLUDED.${c}`).join(", ")}, "updatedAt" = CURRENT_TIMESTAMP` +
      ` WHERE ${changed.join(" OR ")};`,
  );
}
// What this run wrote: rows stamped in the last few seconds.
out.push(
  `SELECT 'dashboard' AS kind, id, name FROM dashboards WHERE "projectId" = ${PROJECT} AND "updatedAt" > now() - interval '5 seconds'` +
    ` UNION ALL SELECT 'chart', id::text, name FROM reports WHERE "projectId" = ${PROJECT} AND "updatedAt" > now() - interval '5 seconds' ORDER BY 1, 3;`,
);
out.push(dryRun ? "ROLLBACK;" : "COMMIT;");
console.log(out.join("\n"));
