// Shared "right / not right" answers that players give on site for a connector.
// Each answer is one empty file named answers/<connector id>/<yes|no>/<time>, so counting needs only a file listing.
// Nothing about the player is stored: no name, no device id.
// shortcut: no limit on how often one device answers, add a rate limit when strangers start to use the page.
import { put, list } from '@vercel/blob';

const ID = /^[a-z]\d{2}$/;  // same shape as the ids in data/umeda-zones.json

export async function POST(request) {
  const text = await request.text();
  let body = null;
  try { if (text.length <= 100) body = JSON.parse(text); } catch {}
  if (!ID.test(body?.id) || (body.answer !== 'yes' && body.answer !== 'no')) return new Response('bad answer', { status: 400 });
  await put(`answers/${body.id}/${body.answer}/${Date.now()}`, '1', { access: 'private', addRandomSuffix: true });
  return new Response(null, { status: 204 });
}

export async function GET() {
  const counts = {};
  let cursor;
  // shortcut: stops at 20,000 answers, keep running totals when the count gets near that.
  for (let page = 0; page < 20; page++) {
    const r = await list({ prefix: 'answers/', limit: 1000, cursor });
    for (const b of r.blobs) {
      const [, id, answer] = b.pathname.split('/');
      if (!ID.test(id) || (answer !== 'yes' && answer !== 'no')) continue;
      counts[id] ??= { yes: 0, no: 0 };
      counts[id][answer]++;
    }
    if (!r.hasMore) break;
    cursor = r.cursor;
  }
  // The CDN keeps the totals for an hour, so a busy page does not list the store on every visit.
  return Response.json(counts, { headers: { 'Cache-Control': 'public, s-maxage=3600' } });
}
