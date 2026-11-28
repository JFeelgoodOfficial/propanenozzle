// Runs in front of every request that reaches Functions (public/_routes.json keeps images, fonts and CSS out).
// Serves the page as normal, then, if the user-agent names a bot or an HTTP tool, saves one record of the
// visit to Firestore "bot_visits". Browsers are not logged. Logging never delays or breaks the response.
//
// Turn it off without a deploy: set the environment variable BOT_LOG=off.
import { addDoc } from "./_lib/firestore.js";
import { classify, networkCheck } from "./_lib/bots.js";

// Never log these: the Retell webhook carries its token in the URL and is called by a server on every phone call.
const SKIP = [/^\/api\/call-webhook/];
// Query parameters whose values are dropped before saving.
const SECRET_PARAM = /token|key|secret|sig|auth|pass/i;
const KEEP_DAYS = 90;

// A cap on writes per minute, per running copy of the function. Cloudflare runs several copies, so the real
// ceiling is a few times this. It stops one aggressive crawler from using up Firestore's free 20,000 writes a day.
const MAX_PER_MINUTE = 40;
let minute = 0, used = 0, dropped = 0;
function allow(now) {
  const m = Math.floor(now / 60000);
  if (m !== minute) { minute = m; used = 0; }
  if (used >= MAX_PER_MINUTE) { dropped++; return false; }
  used++;
  return true;
}

function cleanQuery(url) {
  if (url.pathname.startsWith("/api/")) return "";
  const out = [];
  for (const [k, v] of url.searchParams) out.push(`${k}=${SECRET_PARAM.test(k) ? "(removed)" : v}`);
  return out.join("&").slice(0, 300);
}

export function visitRecord(request, response, bot, now = Date.now()) {
  const url = new URL(request.url);
  const cf = request.cf || {};
  const record = {
    bot: bot.name,
    category: bot.category,
    operator: bot.operator,
    user_agent: (request.headers.get("user-agent") || "").slice(0, 500),
    method: request.method,
    path: url.pathname.slice(0, 300),
    query: cleanQuery(url),
    status: response.status,
    referer: (request.headers.get("referer") || "").slice(0, 300),
    ip: request.headers.get("cf-connecting-ip") || "",
    asn: cf.asn || 0,
    network: cf.asOrganization || "",
    country: cf.country || request.headers.get("cf-ipcountry") || "",
    network_check: networkCheck(bot.name, cf.asn),
    // Present only with Cloudflare's paid Bot Management; on the free plan these fields are absent.
    cf_verified_bot: cf.botManagement ? Boolean(cf.botManagement.verifiedBot) : undefined,
    cf_bot_score: cf.botManagement ? cf.botManagement.score : undefined,
    expire_at: new Date(now + KEEP_DAYS * 86400000),
  };
  if (dropped) { record.dropped_before = dropped; dropped = 0; }
  return record;
}

export async function onRequest(context) {
  const response = await context.next();
  try {
    const { request, env } = context;
    if (env.BOT_LOG === "off" || !env.FIREBASE_PROJECT_ID) return response;
    const path = new URL(request.url).pathname;
    if (SKIP.some((re) => re.test(path))) return response;
    const bot = classify(request.headers.get("user-agent"));
    if (!bot || !allow(Date.now())) return response;
    const record = visitRecord(request, response, bot);
    context.waitUntil(addDoc(env, "bot_visits", record).catch((e) => console.error("bot log:", e.message)));
  } catch (e) {
    console.error("bot log:", e.message);
  }
  return response;
}
