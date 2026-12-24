// Andrisani Servicios Sociales: behavior shared by every page.
// No build step: plain ES module, loaded with <script type="module">.

// WhatsApp number, international format without "+" (Argentina mobile: 549 + area + number).
const WHATSAPP = "5493412596336";
const MAX_PEOPLE = 8;

// ---------- Analytics (OpenPanel). Never send personal data in events. ----------

// Every event says which page it came from, so dashboards can tell which pages bring contacts.
const PAGE = location.pathname.replace(/\/index\.html$/, "/");

function track(name, props = {}) {
  if (typeof window.op === "function") window.op("track", name, { page: PAGE, ...props });
}

// Where on the page a click happened: the callbar, the urgent band, the footer...
const PLACES = [
  [".callbar", "callbar"],
  [".urgent", "urgent"],
  [".site-footer", "footer"],
  [".site-header", "header"],
  [".builder", "builder"],
  [".hero", "hero"],
];

function placeOf(el) {
  const hit = PLACES.find(([selector]) => el.closest(selector));
  return hit ? hit[1] : "content";
}

document.addEventListener("click", (event) => {
  const el = event.target.closest("[data-track]");
  if (!el) return;
  const props = { place: placeOf(el) };
  if (el.dataset.plan) props.plan = el.dataset.plan;
  if (el.dataset.line) props.line = el.dataset.line;
  track(el.dataset.track, props);
});

// ---------- WhatsApp ----------

function whatsappUrl(text) {
  return `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text)}`;
}

function openWhatsapp(text) {
  const url = whatsappUrl(text);
  const opened = window.open(url, "_blank", "noopener");
  if (!opened) window.location.href = url;
}

// ---------- Plans ----------

// Plan A: sepelio + médico a domicilio. Plan C: sepelio only. Both cover a grupo familiar
// of up to 8 people, up to 75 years old when they join. Relatives over 75 are counted apart
// and only get a note: staff follows up on them.
const MAX_OLDER = 4;

function olderNote(older) {
  const who = older === 1 ? "tu familiar mayor" : `tus ${older} familiares mayores`;
  return `Para ${who} de 75 hay una cobertura de sepelio aparte. Te la contamos por WhatsApp.`;
}

export function choosePlans({ young, older, medico }) {
  const plans = [];
  const notes = [];

  if (young === 0) {
    const error =
      older > 0
        ? "Para cubrir solo a personas mayores de 75, escribinos y te contamos las opciones."
        : "Sumá al menos una persona de hasta 75 años.";
    return { plans, notes, error };
  }
  if (young > MAX_PEOPLE) {
    return { plans, notes, error: `Un grupo puede tener hasta ${MAX_PEOPLE} personas. Para más, escribinos.` };
  }
  const letter = medico ? "A" : "C";
  plans.push({ letter, people: young });
  if (older > 0) notes.push(olderNote(older));
  return { plans, notes, error: "" };
}

function peopleText(n) {
  return n === 1 ? "1 persona" : `${n} personas`;
}

export function plansText(plans) {
  return plans.map((p) => `plan ${p.letter} para ${peopleText(p.people)}`).join(" y ");
}

function capitalize(text) {
  return text.charAt(0).toUpperCase() + text.slice(1);
}

function coverageText({ medico }) {
  return medico ? "sepelio y médico a domicilio" : "sepelio";
}

function readGroupFromUrl() {
  const q = new URLSearchParams(window.location.search);
  const num = (key, fallback) => {
    const n = Number.parseInt(q.get(key) ?? "", 10);
    return Number.isFinite(n) && n >= 0 && n <= MAX_PEOPLE ? n : fallback;
  };
  const flag = (key, fallback) => (q.has(key) ? q.get(key) === "1" : fallback);
  return {
    young: num("hasta75", 2),
    older: Math.min(num("mayores75", 0), MAX_OLDER),
    medico: flag("medico", true),
  };
}

function groupQuery(g) {
  return new URLSearchParams({
    hasta75: g.young,
    mayores75: g.older,
    medico: g.medico ? "1" : "0",
  }).toString();
}

// ---------- Group builder (home page) ----------

function setupBuilder(root) {
  const state = readGroupFromUrl();
  const seats = root.querySelectorAll(".seat");
  const outYoung = root.querySelector("[data-out='young']");
  const outOlder = root.querySelector("[data-out='older']");
  const resultPlan = root.querySelector(".result-plan");
  const resultNote = root.querySelector(".result-note");
  const go = root.querySelector("[data-go]");
  const seatsLabel = root.querySelector(".seats");
  const olderRow = root.querySelector("[data-older-row]");
  let started = false;

  function render() {
    // Relatives over 75 are only an extra for a group: hidden until the group has someone.
    if (state.young === 0) state.older = 0;
    olderRow.hidden = state.young === 0;

    seats.forEach((seat, i) => {
      seat.classList.toggle("young", i < state.young);
    });
    outYoung.textContent = state.young;
    outOlder.textContent = state.older;
    seatsLabel.setAttribute("aria-label", `${peopleText(state.young)} en el grupo, de un máximo de ${MAX_PEOPLE}`);

    root.querySelector("[data-step='young'][data-dir='-1']").disabled = state.young === 0;
    root.querySelector("[data-step='young'][data-dir='1']").disabled = state.young >= MAX_PEOPLE;
    root.querySelector("[data-step='older'][data-dir='-1']").disabled = state.older === 0;
    root.querySelector("[data-step='older'][data-dir='1']").disabled = state.older >= MAX_OLDER;

    const { plans, notes, error } = choosePlans(state);
    if (error) {
      resultPlan.textContent = error;
      resultNote.textContent = notes.join(" ");
      go.hidden = true;
      return;
    }
    resultPlan.textContent = capitalize(plansText(plans));
    resultNote.textContent = notes.join(" ");
    go.hidden = false;
    go.href = `afiliate.html?${groupQuery(state)}`;
    go.dataset.plan = plans.map((p) => p.letter).join("+");
  }

  function start() {
    if (started) return;
    started = true;
    track("signup_start", { from: "builder" });
  }

  root.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-step]");
    if (!btn || btn.disabled) return;
    start();
    const key = btn.dataset.step;
    const dir = Number(btn.dataset.dir);
    state[key] = Math.max(0, state[key] + dir);
    render();
  });

  root.querySelectorAll("input[type='checkbox']").forEach((box) => {
    box.checked = state[box.name];
    box.addEventListener("change", () => {
      start();
      state[box.name] = box.checked;
      render();
    });
  });

  render();
}

// ---------- Forms that end in a WhatsApp message ----------

function fieldValue(form, name) {
  const el = form.elements.namedItem(name);
  return el ? String(el.value).trim() : "";
}

function setupSignupForm(form) {
  const g = readGroupFromUrl();
  form.elements.hasta75.value = g.young;
  form.elements.mayores75.value = g.older;
  form.elements.medico.checked = g.medico;

  const summary = form.querySelector("[data-summary]");
  const errorBox = form.querySelector(".form-error");
  let started = false;

  function readGroup() {
    const n = (name) => {
      const v = Number.parseInt(form.elements[name].value, 10);
      return Number.isFinite(v) && v >= 0 ? v : 0;
    };
    return {
      young: n("hasta75"),
      older: n("mayores75"),
      medico: form.elements.medico.checked,
    };
  }

  function update() {
    const group = readGroup();
    const { plans, notes, error } = choosePlans(group);
    const head = error || `${capitalize(plansText(plans))}.`;
    summary.textContent = `${head} ${notes.join(" ")}`.trim();
  }

  form.addEventListener("input", () => {
    if (!started) {
      started = true;
      track("signup_start", { from: "form" });
    }
    update();
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const group = readGroup();
    const { plans, error } = choosePlans(group);
    let problem = error;
    if (!problem && !fieldValue(form, "nombre")) problem = "Escribí tu nombre.";
    if (!problem && !fieldValue(form, "localidad")) problem = "Escribí tu barrio o localidad.";
    if (!problem && !form.elements.consentimiento.checked) {
      problem = "Para seguir, aceptá la política de privacidad.";
    }
    errorBox.textContent = problem;
    if (problem) return;

    const lines = [
      "Hola, quiero afiliarme a Andrisani.",
      `Cobertura: ${coverageText(group)}.`,
      `Grupo: ${peopleText(group.young)} de hasta 75 años.`,
      `Plan sugerido: ${plansText(plans)}.`,
      `Nombre: ${fieldValue(form, "nombre")}.`,
      `Barrio o localidad: ${fieldValue(form, "localidad")}.`,
    ];
    if (group.older > 0) {
      lines.push(`También quiero consultar por ${group.older === 1 ? "un familiar mayor" : `${group.older} familiares mayores`} de 75.`);
    }
    const msg = fieldValue(form, "mensaje");
    if (msg) lines.push(`Consulta: ${msg}`);

    track("signup_submit", { plan: plans.map((p) => p.letter).join("+") });
    openWhatsapp(lines.join("\n"));
  });

  update();
}

function setupB2bForm(form) {
  const errorBox = form.querySelector(".form-error");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    let problem = "";
    if (!fieldValue(form, "organizacion")) problem = "Escribí el nombre de la organización.";
    else if (!fieldValue(form, "contacto")) problem = "Escribí tu nombre.";
    else if (!form.elements.consentimiento.checked) problem = "Para seguir, aceptá la política de privacidad.";
    errorBox.textContent = problem;
    if (problem) return;

    const lines = [
      "Hola, quiero consultar por un convenio con Andrisani.",
      `Organización: ${fieldValue(form, "organizacion")} (${fieldValue(form, "tipo")}).`,
      `Cantidad aproximada de personas: ${fieldValue(form, "personas") || "a definir"}.`,
      `Contacto: ${fieldValue(form, "contacto")}.`,
    ];
    const msg = fieldValue(form, "mensaje");
    if (msg) lines.push(`Mensaje: ${msg}`);

    track("b2b_submit", { tipo: fieldValue(form, "tipo") });
    openWhatsapp(lines.join("\n"));
  });
}

function setupWithdrawalForm(form) {
  const errorBox = form.querySelector(".form-error");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    let problem = "";
    if (!fieldValue(form, "nombre")) problem = "Escribí el nombre del titular.";
    else if (!fieldValue(form, "dni")) problem = "Escribí el DNI del titular.";
    errorBox.textContent = problem;
    if (problem) return;

    const lines = [
      "Hola, quiero dar de baja mi afiliación (botón de arrepentimiento).",
      `Titular: ${fieldValue(form, "nombre")}.`,
      `DNI: ${fieldValue(form, "dni")}.`,
    ];
    const socio = fieldValue(form, "socio");
    if (socio) lines.push(`Número de socio: ${socio}.`);
    openWhatsapp(lines.join("\n"));
  });
}

// ---------- Navigation and footer ----------

function setupNav() {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("nav");
  if (!toggle || !nav) return;
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
  });
}

setupNav();
document.querySelectorAll("[data-year]").forEach((el) => {
  el.textContent = new Date().getFullYear();
});
document.querySelectorAll("[data-builder]").forEach(setupBuilder);
document.querySelectorAll("form[data-form='signup']").forEach(setupSignupForm);
document.querySelectorAll("form[data-form='b2b']").forEach(setupB2bForm);
document.querySelectorAll("form[data-form='withdrawal']").forEach(setupWithdrawalForm);
