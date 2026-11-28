// Names a request's user-agent as a known bot, an HTTP tool, or nothing (a normal browser).
// A user-agent is whatever the client chooses to send, so this only catches bots that say what they are.
// Scrapers that send an ordinary Chrome user-agent pass as browsers.
//
// Categories:
//   ai_user      fetched because a person asked an AI assistant something (the closest thing to a customer question)
//   ai_search    builds an AI assistant's search index
//   ai_training  collects pages to train models
//   search       search engine crawler
//   seo          SEO and backlink tools
//   preview      link previews when someone pastes a URL into a chat or social app
//   monitor      uptime checkers
//   tool         HTTP libraries and headless browsers: scripts, scrapers, or a developer testing
//   unknown_bot  says "bot", "crawler" or "spider" but isn't in the list
//   no_user_agent  sent no user-agent at all

// [regex, name, operator, category]. Checked in order; the first match wins.
const BOTS = [
  [/ChatGPT-User/i, "ChatGPT-User", "OpenAI", "ai_user"],
  [/Claude-User/i, "Claude-User", "Anthropic", "ai_user"],
  [/Perplexity-User/i, "Perplexity-User", "Perplexity", "ai_user"],
  [/MistralAI-User/i, "MistralAI-User", "Mistral", "ai_user"],
  [/Meta-ExternalFetcher/i, "Meta-ExternalFetcher", "Meta", "ai_user"],

  [/OAI-SearchBot/i, "OAI-SearchBot", "OpenAI", "ai_search"],
  [/Claude-SearchBot/i, "Claude-SearchBot", "Anthropic", "ai_search"],
  [/PerplexityBot/i, "PerplexityBot", "Perplexity", "ai_search"],
  [/DuckAssistBot/i, "DuckAssistBot", "DuckDuckGo", "ai_search"],
  [/YouBot/i, "YouBot", "You.com", "ai_search"],

  [/GPTBot/i, "GPTBot", "OpenAI", "ai_training"],
  [/ClaudeBot|anthropic-ai/i, "ClaudeBot", "Anthropic", "ai_training"],
  [/CCBot/i, "CCBot", "Common Crawl", "ai_training"],
  [/Bytespider/i, "Bytespider", "ByteDance", "ai_training"],
  [/Meta-ExternalAgent/i, "Meta-ExternalAgent", "Meta", "ai_training"],
  [/Google-CloudVertexBot/i, "Google-CloudVertexBot", "Google", "ai_training"],
  [/Amazonbot/i, "Amazonbot", "Amazon", "ai_training"],
  [/Applebot-Extended/i, "Applebot-Extended", "Apple", "ai_training"],
  [/cohere-ai|cohere-training/i, "cohere-ai", "Cohere", "ai_training"],
  [/Diffbot/i, "Diffbot", "Diffbot", "ai_training"],
  [/AI2Bot/i, "AI2Bot", "Allen Institute for AI", "ai_training"],
  [/Timpibot/i, "Timpibot", "Timpi", "ai_training"],
  [/ImagesiftBot/i, "ImagesiftBot", "Hive", "ai_training"],
  [/omgili/i, "omgili", "Webz.io", "ai_training"],

  [/Google-InspectionTool/i, "Google-InspectionTool", "Google", "search"],
  [/GoogleOther/i, "GoogleOther", "Google", "search"],
  [/Googlebot/i, "Googlebot", "Google", "search"],
  [/AdsBot-Google|Mediapartners-Google/i, "AdsBot-Google", "Google", "search"],
  [/bingbot|BingPreview|msnbot/i, "Bingbot", "Microsoft", "search"],
  [/Applebot/i, "Applebot", "Apple", "search"],
  [/DuckDuckBot/i, "DuckDuckBot", "DuckDuckGo", "search"],
  [/YandexBot|YandexImages/i, "YandexBot", "Yandex", "search"],
  [/Baiduspider/i, "Baiduspider", "Baidu", "search"],
  [/PetalBot/i, "PetalBot", "Huawei", "search"],
  [/SeznamBot/i, "SeznamBot", "Seznam", "search"],
  [/Qwantbot|Qwant/i, "Qwantbot", "Qwant", "search"],
  [/Slurp/i, "Yahoo Slurp", "Yahoo", "search"],

  [/AhrefsBot|AhrefsSiteAudit/i, "AhrefsBot", "Ahrefs", "seo"],
  [/SemrushBot|SiteAuditBot/i, "SemrushBot", "Semrush", "seo"],
  [/MJ12bot/i, "MJ12bot", "Majestic", "seo"],
  [/DotBot/i, "DotBot", "Moz", "seo"],
  [/rogerbot/i, "rogerbot", "Moz", "seo"],
  [/Screaming Frog/i, "Screaming Frog", "Screaming Frog", "seo"],
  [/serpstatbot/i, "serpstatbot", "Serpstat", "seo"],
  [/DataForSeoBot/i, "DataForSeoBot", "DataForSEO", "seo"],
  [/BLEXBot/i, "BLEXBot", "WebMeUp", "seo"],
  [/barkrowler/i, "Barkrowler", "Babbar", "seo"],

  [/facebookexternalhit|facebookcatalog/i, "facebookexternalhit", "Meta", "preview"],
  [/Twitterbot/i, "Twitterbot", "X", "preview"],
  [/LinkedInBot/i, "LinkedInBot", "LinkedIn", "preview"],
  [/Slackbot/i, "Slackbot", "Slack", "preview"],
  [/Discordbot/i, "Discordbot", "Discord", "preview"],
  [/WhatsApp/i, "WhatsApp", "Meta", "preview"],
  [/TelegramBot/i, "TelegramBot", "Telegram", "preview"],
  [/redditbot/i, "redditbot", "Reddit", "preview"],
  [/Pinterestbot/i, "Pinterestbot", "Pinterest", "preview"],

  [/UptimeRobot/i, "UptimeRobot", "UptimeRobot", "monitor"],
  [/Pingdom/i, "Pingdom", "SolarWinds", "monitor"],
  [/StatusCake/i, "StatusCake", "StatusCake", "monitor"],
  [/Better ?Uptime|Betterstack/i, "Better Stack", "Better Stack", "monitor"],

  [/HeadlessChrome/i, "HeadlessChrome", "", "tool"],
  [/PhantomJS/i, "PhantomJS", "", "tool"],
  [/Puppeteer|Playwright/i, "Puppeteer/Playwright", "", "tool"],
  [/Scrapy/i, "Scrapy", "", "tool"],
  [/^curl\//i, "curl", "", "tool"],
  [/^Wget/i, "Wget", "", "tool"],
  [/python-requests/i, "python-requests", "", "tool"],
  [/python-httpx|aiohttp|python-urllib|Python\//i, "Python HTTP", "", "tool"],
  [/Go-http-client/i, "Go-http-client", "", "tool"],
  [/okhttp/i, "okhttp", "", "tool"],
  [/axios/i, "axios", "", "tool"],
  [/node-fetch|undici|^node$/i, "Node HTTP", "", "tool"],
  [/^Java\/|Apache-HttpClient/i, "Java HTTP", "", "tool"],
  [/libwww-perl/i, "libwww-perl", "", "tool"],
  [/^Ruby|Faraday/i, "Ruby HTTP", "", "tool"],
  [/^PHP|GuzzleHttp/i, "PHP HTTP", "", "tool"],
];

const GENERIC = /bot\b|bot\/|crawl|spider|scrape|fetcher/i;

// Returns { name, operator, category } or null for a request that looks like a browser.
export function classify(ua) {
  const s = (ua || "").trim();
  if (!s) return { name: "(none)", operator: "", category: "no_user_agent" };
  for (const [re, name, operator, category] of BOTS) if (re.test(s)) return { name, operator, category };
  if (GENERIC.test(s)) {
    const m = s.match(/([A-Za-z0-9._-]*(?:bot|crawler|spider|scraper|fetcher)[A-Za-z0-9._-]*)/i);
    return { name: m ? m[1] : "unknown", operator: "", category: "unknown_bot" };
  }
  return null;
}

// Anyone can send "Googlebot". The network a request came from is harder to fake, so for the two bots whose
// networks are fixed and well known, compare them. Returns "match", "mismatch", or "" when there is nothing to check.
const NETWORKS = {
  Googlebot: [15169], "Google-InspectionTool": [15169], GoogleOther: [15169], "AdsBot-Google": [15169],
  Bingbot: [8075],
};
export function networkCheck(name, asn) {
  const want = NETWORKS[name];
  if (!want || !asn) return "";
  return want.includes(Number(asn)) ? "match" : "mismatch";
}
