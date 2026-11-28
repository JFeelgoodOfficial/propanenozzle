// Summarise the bot visits saved by functions/_middleware.js.  Usage (Node 18+):
//   FIREBASE_PROJECT_ID=... FIREBASE_CLIENT_EMAIL=... FIREBASE_PRIVATE_KEY="$(cat key.pem)" node scripts/bot-report.mjs [days]
// days defaults to 7. For every row as CSV instead: node scripts/export-leads.mjs bot_visits > bots.csv
import { signJwt } from "../functions/_lib/firestore.js";

const env = process.env;
const days = Number(process.argv[2]) || 7;
const since = new Date(Date.now() - days * 86400000);

const tok = await (await fetch("https://oauth2.googleapis.com/token", {
  method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: await signJwt(env) }),
})).json();
if (!tok.access_token) { console.error(tok); process.exit(1); }

const r = await fetch(`https://firestore.googleapis.com/v1/projects/${env.FIREBASE_PROJECT_ID}/databases/(default)/documents:runQuery`, {
  method: "POST",
  headers: { Authorization: `Bearer ${tok.access_token}`, "Content-Type": "application/json" },
  body: JSON.stringify({ structuredQuery: {
    from: [{ collectionId: "bot_visits" }],
    where: { fieldFilter: { field: { fieldPath: "created_at" }, op: "GREATER_THAN_OR_EQUAL", value: { timestampValue: since.toISOString() } } },
    orderBy: [{ field: { fieldPath: "created_at" }, direction: "ASCENDING" }],
    limit: 50000,
  } }),
});
if (!r.ok) { console.error(r.status, await r.text()); process.exit(1); }
const val = (v) => v.stringValue ?? (v.integerValue != null ? Number(v.integerValue) : undefined) ?? v.doubleValue ?? v.booleanValue ?? v.timestampValue ?? "";
const rows = (await r.json()).filter((x) => x.document)
  .map((x) => Object.fromEntries(Object.entries(x.document.fields || {}).map(([k, v]) => [k, val(v)])));

const count = (arr, key) => {
  const m = new Map();
  for (const x of arr) { const k = typeof key === "function" ? key(x) : x[key]; m.set(k, (m.get(k) || 0) + 1); }
  return [...m].sort((a, b) => b[1] - a[1]);
};
const day = (t) => String(t).slice(0, 10);
const line = (s = "") => console.log(s);

line(`Bot visits, last ${days} day${days === 1 ? "" : "s"} (since ${day(since.toISOString())}): ${rows.length}`);
const dropped = rows.reduce((n, x) => n + (Number(x.dropped_before) || 0), 0);
if (dropped) line(`Not saved because of the per-minute cap: about ${dropped} more`);
if (!rows.length) process.exit(0);

line("\nBy category");
for (const [c, n] of count(rows, "category")) line(`  ${String(n).padStart(6)}  ${c}`);

line("\nBy bot");
for (const [name, n] of count(rows, "bot")) {
  const mine = rows.filter((x) => x.bot === name);
  const pages = new Set(mine.map((x) => x.path)).size;
  const bad = mine.filter((x) => x.network_check === "mismatch").length;
  line(`  ${String(n).padStart(6)}  ${name} (${mine[0].category})  ${pages} page${pages === 1 ? "" : "s"}, ${day(mine[0].created_at)} to ${day(mine.at(-1).created_at)}${bad ? `, ${bad} from the wrong network (fake)` : ""}`);
  for (const [p, k] of count(mine, "path").slice(0, 5)) line(`            ${String(k).padStart(4)}  ${p}`);
}

const asked = rows.filter((x) => x.category === "ai_user");
line("\nPages AI assistants fetched to answer someone's question");
if (!asked.length) line("  none");
for (const [p, n] of count(asked, "path")) {
  const who = count(asked.filter((x) => x.path === p), "bot").map(([b, k]) => `${b} ${k}`).join(", ");
  line(`  ${String(n).padStart(6)}  ${p}  (${who})`);
}

const api = rows.filter((x) => String(x.path).startsWith("/api/"));
if (api.length) {
  line("\nBots calling the site's API (quote form, chat)");
  for (const [k, n] of count(api, (x) => `${x.method} ${x.path} ${x.status}  ${x.bot}`)) line(`  ${String(n).padStart(6)}  ${k}`);
}

const robots = count(rows.filter((x) => x.path === "/robots.txt"), "bot");
line("\nRead robots.txt: " + (robots.length ? robots.map(([b, n]) => `${b} ${n}`).join(", ") : "none"));
