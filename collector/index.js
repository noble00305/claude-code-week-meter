// week-meter collector: accepts opt-in readings, stores 4 values, serves aggregate counts.
const PLANS = new Set(["pro", "max5", "max20", "ultra", "unknown"]);
const json = (o, s = 200) => new Response(JSON.stringify(o), {
  status: s, headers: { "Content-Type": "application/json", "Access-Control-Allow-Origin": "*" } });

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === "/v1/reading" && req.method === "POST") {
      let b; try { b = await req.json(); } catch { return json({ ok: false }, 400); }
      const pct = Number(b.pct), reset = Math.trunc(Number(b.resets_at));
      const plan = PLANS.has(b.plan) ? b.plan : "unknown";
      const now = Math.floor(Date.now() / 1000);
      if (!(pct >= 0 && pct <= 100) || !(reset > now - 3600 && reset < now + 8 * 86400)) return json({ ok: false }, 400);
      await env.DB.prepare("INSERT INTO readings VALUES (?1, ?2, ?3, ?4)")
        .bind(now - (now % 3600), Math.round(pct * 10) / 10, reset, plan).run();
      return json({ ok: true });
    }
    if (url.pathname === "/v1/summary") {
      const since = Math.floor(Date.now() / 1000) - 8 * 86400;
      const { results } = await env.DB.prepare(
        `SELECT strftime('%Y-%m-%d', received_hour, 'unixepoch') AS day, plan,
                COUNT(*) AS readings, COUNT(DISTINCT resets_at) AS reset_times,
                ROUND(AVG(pct), 1) AS avg_pct, MAX(pct) AS max_pct
         FROM readings WHERE received_hour >= ?1 GROUP BY day, plan ORDER BY day`).bind(since).all();
      return json({ note: "Opt-in readings only: percent used, reset time, plan. No identifiers are stored.", days: results });
    }
    return new Response("week-meter collector · https://github.com/noble00305/claude-code-week-meter", { status: 200 });
  },
};
