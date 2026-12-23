// Liest NEWS (Beiträge) und REG (Projekte) aus der gebauten index.html und gibt
// sie als JSON aus. build.py erzeugt daraus die Teilen-Seiten, den RSS-Feed und die Sitemap.
// Aufruf: node werkzeug/daten.mjs index.html
import fs from 'fs'; import vm from 'vm';
const s = fs.readFileSync(process.argv[2], 'utf8');
const js = s.slice(s.lastIndexOf('<script>') + 8, s.lastIndexOf('</script>'));
const ctx = { document: { getElementById: () => ({}), querySelectorAll: () => [], body: { classList: {} } },
              location: { hash: '' }, window: { addEventListener() {} }, navigator: {}, console };
vm.createContext(ctx);
vm.runInContext(js.slice(0, js.indexOf('const VIEWS = {}')) + ';globalThis.__ = {NEWS, REG};', ctx);
const text = h => String(h || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const kurz = (t, n = 200) => t.length > n ? t.slice(0, t.lastIndexOf(' ', n)) + '…' : t;
const { NEWS, REG } = ctx.__;
console.log(JSON.stringify({
  beitraege: NEWS.map(n => ({ slug: n.slug, titel: n.t, datum: n.d, online: n.pub || null, bild: n.img || null,
                              text: kurz(text(n.x || n.body)) })),
  projekte: REG.map(p => ({ slug: p.slug, titel: p.t, bild: p.img || null, text: kurz(text(p.u)) })),
}));
