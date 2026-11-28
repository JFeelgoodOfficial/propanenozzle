// Checks the bot classifier and the middleware without touching Firestore.  Usage: node scripts/test-bots.mjs
import { classify, networkCheck } from "../functions/_lib/bots.js";
import { onRequest, visitRecord } from "../functions/_middleware.js";

let fail = 0, checks = 0;
const eq = (label, got, want) => {
  checks++;
  if (JSON.stringify(got) !== JSON.stringify(want)) { fail++; console.log(`FAIL ${label}\n  got  ${JSON.stringify(got)}\n  want ${JSON.stringify(want)}`); }
};

const CASES = [
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ChatGPT-User/1.0; +https://openai.com/bot", "ChatGPT-User", "ai_user"],
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)", "GPTBot", "ai_training"],
  ["Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)", "OAI-SearchBot", "ai_search"],
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +claudebot@anthropic.com)", "ClaudeBot", "ai_training"],
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-User/1.0; +Claude-User@anthropic.com)", "Claude-User", "ai_user"],
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)", "Perplexity-User", "ai_user"],
  ["Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)", "PerplexityBot", "ai_search"],
  ["CCBot/2.0 (https://commoncrawl.org/faq/)", "CCBot", "ai_training"],
  ["Mozilla/5.0 (Linux; Android 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Mobile Safari/537.36 (compatible; Bytespider; spider-feedback@bytedance.com)", "Bytespider", "ai_training"],
  ["Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "Googlebot", "search"],
  ["Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "Googlebot", "search"],
  ["Mozilla/5.0 (compatible; Google-InspectionTool/1.0;)", "Google-InspectionTool", "search"],
  ["Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)", "Bingbot", "search"],
  ["Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.1.1 Safari/605.1.15 (Applebot/0.1; +http://www.apple.com/go/applebot)", "Applebot", "search"],
  ["Mozilla/5.0 (compatible; AhrefsBot/7.0; +http://ahrefs.com/robot/)", "AhrefsBot", "seo"],
  ["Mozilla/5.0 (compatible; SemrushBot/7~bl; +http://www.semrush.com/bot.html)", "SemrushBot", "seo"],
  ["facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)", "facebookexternalhit", "preview"],
  ["Slackbot-LinkExpanding 1.0 (+https://api.slack.com/robots)", "Slackbot", "preview"],
  ["curl/8.5.0", "curl", "tool"],
  ["python-requests/2.31.0", "python-requests", "tool"],
  ["Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/120.0.0.0 Safari/537.36", "HeadlessChrome", "tool"],
  ["Go-http-client/2.0", "Go-http-client", "tool"],
  ["Mozilla/5.0 (compatible; SomeNewBot/1.0; +https://example.com)", "SomeNewBot", "unknown_bot"],
  ["", "(none)", "no_user_agent"],
];
for (const [ua, name, category] of CASES) {
  const got = classify(ua);
  eq(`classify ${name}`, got && [got.name, got.category], [name, category]);
}

// Ordinary browsers must not be logged.
for (const ua of [
  "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
  "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 14.7; rv:133.0) Gecko/20100101 Firefox/133.0",
  "Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36",
  "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
]) eq(`browser ${ua.slice(0, 50)}`, classify(ua), null);

eq("Googlebot from Google", networkCheck("Googlebot", 15169), "match");
eq("Googlebot from elsewhere", networkCheck("Googlebot", 16509), "mismatch");
eq("GPTBot not checked", networkCheck("GPTBot", 8075), "");

// Middleware: a fake Cloudflare context that records what would be saved.
const realFetch = globalThis.fetch;
const saved = [];
globalThis.fetch = async (url, init) => {
  if (String(url).includes("oauth2")) return new Response(JSON.stringify({ access_token: "t", expires_in: 3600 }));
  saved.push(JSON.parse(init.body).fields);
  return new Response(JSON.stringify({ name: "doc" }));
};
const { generateKeyPairSync } = await import("node:crypto");
const pem = generateKeyPairSync("rsa", { modulusLength: 2048 }).privateKey.export({ type: "pkcs8", format: "pem" });
const env = { FIREBASE_PROJECT_ID: "p", FIREBASE_CLIENT_EMAIL: "x@p.iam.gserviceaccount.com", FIREBASE_PRIVATE_KEY: pem };

async function run(path, ua, e = env) {
  const waits = [];
  const request = new Request(`https://propanenozzle.com${path}`, { headers: ua ? { "user-agent": ua, "cf-connecting-ip": "203.0.113.9" } : {} });
  Object.defineProperty(request, "cf", { value: { asn: 16509, asOrganization: "Amazon.com, Inc.", country: "US" } });
  const res = await onRequest({ request, env: e, next: async () => new Response("page", { status: 200 }), waitUntil: (p) => waits.push(p) });
  await Promise.all(waits);
  return res;
}

let res = await run("/guides/gg40-flow-rate.html?utm_source=chatgpt.com&token=abc", CASES[0][0]);
eq("page still served", [res.status, await res.text()], [200, "page"]);
eq("one record saved", saved.length, 1);
const f = saved[0] || {};
eq("record bot", f.bot?.stringValue, "ChatGPT-User");
eq("record path", f.path?.stringValue, "/guides/gg40-flow-rate.html");
eq("secret query removed", f.query?.stringValue, "utm_source=chatgpt.com&token=(removed)");
eq("record network", [f.asn?.integerValue, f.network?.stringValue], ["16509", "Amazon.com, Inc."]);
eq("record has expiry", Boolean(f.expire_at?.timestampValue), true);

await run("/", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36");
eq("browser not saved", saved.length, 1);
await run("/api/call-webhook?token=secret", "axios/1.7.0");
eq("call webhook never saved", saved.length, 1);
await run("/", "curl/8.5.0", { ...env, BOT_LOG: "off" });
eq("BOT_LOG=off saves nothing", saved.length, 1);
await run("/", "curl/8.5.0", {});
eq("no Firestore config saves nothing", saved.length, 1);

const fake = visitRecord(Object.assign(new Request("https://propanenozzle.com/", { headers: { "user-agent": CASES[9][0] } }), {}),
  new Response(""), classify(CASES[9][0]));
eq("no cf object is fine", fake.network_check, "");

// Firestore failing must not break the page.
globalThis.fetch = async () => { throw new Error("down"); };
const quiet = console.error; console.error = () => {};
res = await run("/", "curl/8.5.0");
console.error = quiet;
eq("Firestore down, page still served", res.status, 200);
globalThis.fetch = realFetch;

console.log(fail ? `${fail} failed` : `all ${checks} checks passed`);
process.exit(fail ? 1 : 0);
