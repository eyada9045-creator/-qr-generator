/* Every page listed in sitemap.xml must be reachable and carry the basics:
   HTTP 200, a title, a meta description, exactly one <h1>, and for Arabic pages
   the right lang/dir on <html>. */
const { test, expect } = require('@playwright/test');

function htmlTagOf(html) {
  return (/<html\b[^>]*>/i.exec(html) || [''])[0];
}

function titleOf(html) {
  const match = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(html);
  return match ? match[1].trim() : '';
}

function metaDescriptionOf(html) {
  const tags = html.match(/<meta\b[^>]*>/gi) || [];
  for (const tag of tags) {
    if (/name\s*=\s*["']description["']/i.test(tag)) {
      const content = /content\s*=\s*["']([\s\S]*?)["']/i.exec(tag);
      if (content) return content[1].trim();
    }
  }
  return '';
}

test.describe('sitemap', () => {
  // The crawl checks mark-up, not layout, so it only needs to run once.
  test.skip(({ isMobile }) => isMobile, 'sitemap crawl runs in the desktop project only');

  test('every URL in sitemap.xml is healthy and complete', async ({ request }, testInfo) => {
    testInfo.setTimeout(300_000);

    const sitemapResponse = await request.get('/sitemap.xml');
    expect(sitemapResponse.status(), 'GET /sitemap.xml').toBe(200);
    const sitemap = await sitemapResponse.text();

    const urls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((match) => match[1].trim());
    expect(urls.length, 'sitemap.xml should list the pages').toBeGreaterThan(10);

    const problems = [];

    for (const url of urls) {
      const parsed = new URL(url);
      const path = `${parsed.pathname}${parsed.search}`;
      const response = await request.get(path);

      if (response.status() !== 200) {
        problems.push(`${url} -> HTTP ${response.status()}`);
        continue;
      }

      const html = await response.text();

      if (!titleOf(html)) problems.push(`${url} -> no <title>`);
      if (!metaDescriptionOf(html)) problems.push(`${url} -> no meta description`);

      const h1Count = (html.match(/<h1[\s>]/gi) || []).length;
      if (h1Count !== 1) problems.push(`${url} -> ${h1Count} <h1> elements`);

      if (parsed.pathname === '/ar' || parsed.pathname.startsWith('/ar/')) {
        const htmlTag = htmlTagOf(html);
        if (!/lang\s*=\s*["']ar["']/i.test(htmlTag)) {
          problems.push(`${url} -> <html> is not lang="ar": ${htmlTag}`);
        }
        if (!/dir\s*=\s*["']rtl["']/i.test(htmlTag)) {
          problems.push(`${url} -> <html> is not dir="rtl": ${htmlTag}`);
        }
      }
    }

    expect(problems, `\n${problems.join('\n')}\n`).toEqual([]);
  });
});
