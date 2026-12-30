const wikipediaLabels = {
  en: {name: 'Wikipedia', newTab: 'opens in a new tab'},
  es: {name: 'Wikipedia', newTab: 'se abre en una pestaña nueva'},
  ar: {name: 'ويكيبيديا', newTab: 'يفتح في علامة تبويب جديدة'},
};

const wikipediaScopedForms = {
  entropy: ['entropy', 'entropía', 'إنتروبيا', 'الإنتروبيا', 'الانتروبيا', 'الإنتروبي'],
  lagrangian: ['Lagrangian', 'Lagrangians', 'lagrangiano', 'lagrangianos', 'لاغرانجيان', 'لاغرانجي', 'اللاغرانجي'],
  hamiltonian: ['Hamiltonian', 'Hamiltonians', 'hamiltoniano', 'hamiltonianos', 'هاميلتوني'],
  beta: ['beta function', 'beta functions', 'función beta', 'دالة بيتا'],
  spin: ['spin', 'spins'],
  flavor: ['flavor', 'flavour', 'flavors', 'flavours'],
  momentum: ['momentum', 'momenta'],
  inflation: ['inflation', 'inflación', 'التضخم'],
  circuit: ['circuit breaker', 'circuit breakers', 'interruptor automático', 'قاطع الدارة'],
  pressure: ['pressure', 'presión', 'الضغط'],
  fire: ['fire', 'fires', 'incendio', 'incendios', 'حريق', 'الحريق'],
  impulse: ['impulse', 'impulses', 'impulso', 'الدفع'],
  catalog: ['catalog', 'catalogue', 'catálogo', 'الفهرس'],
};

const wikipediaForms = new Map(Object.entries({...wikipediaArticleForms, ...wikipediaScopedForms})
  .flatMap(([title, forms]) => forms.map(form => [glossaryNormalize(form), title])));
const wikipediaPattern = new RegExp(
  '(?<![\\p{L}\\p{N}\\p{M}\\p{Pd}_])(?:' + [...wikipediaForms.keys()]
    .sort((a, b) => b.length - a.length)
    .map(form => form.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/-/g, '[-‐‑‒–—−]').replace(/ /g, '\\s+')
      .replace(/\p{Script=Arabic}/gu, '$&\\p{M}*'))
    .join('|') + ')(?![\\p{L}\\p{N}\\p{M}\\p{Pd}_])',
  'giu',
);

function wikipediaTitle(form, {page, physics, context}) {
  const key = wikipediaForms.get(glossaryNormalize(form));
  switch (key) {
    case 'entropy':
      if (/shannon|information theor|bits? per|(?:in|en) nats|teoría de la información|نظرية المعلومات/i.test(context) || page === 'dynamics-survivorship') return 'Entropy (information theory)';
      if (/black[- ]hole|event horizon|bekenstein|hawking|agujero negro|ثقب أسود/i.test(context) || page === 'cosmos-horizon-entropy') return 'Black hole thermodynamics';
      return 'Entropy';
    case 'lagrangian':
      return physics && !/classical mechanics|generalized coordinates|mecánica clásica/i.test(context)
        ? 'Lagrangian (field theory)' : 'Lagrangian mechanics';
    case 'hamiltonian':
      if (physics) return 'Hamiltonian (quantum mechanics)';
      return /classical mechanics|mecánica clásica/i.test(context) ? 'Hamiltonian mechanics' : undefined;
    case 'beta':
      if (/Euler|gamma function|función gamma/i.test(context)) return 'Beta function';
      return physics ? 'Beta function (physics)' : undefined;
    case 'spin':
      return physics || page === 'helium' ? 'Spin (physics)' : undefined;
    case 'flavor':
      return physics ? 'Flavor (particle physics)' : undefined;
    case 'momentum':
      return physics ? 'Momentum' : undefined;
    case 'inflation':
      return page === 'cosmos' || page.startsWith('cosmos-') ? 'Inflation (cosmology)' : undefined;
    case 'circuit':
      if (page === 'black-monday') return 'Trading curb';
      return /electric|voltage|wiring|eléctric|كهرب/i.test(context) ? 'Circuit breaker' : undefined;
    case 'pressure':
      return ['water-tank', 'pump-outage', 'second-shock', 'cistern'].includes(page) ? 'Pressure' : undefined;
    case 'fire':
      return page === 'forest' ? 'Wildfire' : undefined;
    case 'impulse':
      return page === 'recipe' ? 'Impulse (physics)' : undefined;
    case 'catalog':
      return page === 'library' ? 'Library catalog' : undefined;
    default:
      return key;
  }
}

function createWikipediaReference(word, titles, language) {
  const labels = wikipediaLabels[language];
  const edition = titles[language] ? language : 'en';
  const [title, section] = titles[edition].split('#');
  const article = encodeURIComponent(title.replaceAll(' ', '_'));
  const fragment = section ? '#' + encodeURIComponent(section.replaceAll(' ', '_')) : '';
  const anchor = link(word, `https://${edition}.wikipedia.org/wiki/${article}${fragment}`);
  anchor.className = 'wikipedia-term';
  anchor.target = '_blank';
  anchor.rel = 'noopener noreferrer';
  anchor.hreflang = edition;
  anchor.setAttribute('aria-label', `${word} · ${labels.name} · ${locales[edition].name} · ${labels.newTab}`);
  return anchor;
}

const wikipediaExcluded = 'a,button,select,textarea,img,svg,math,code,pre,script,style,br,[hidden],[aria-hidden="true"],[aria-live],[role="status"],.glossary-popover,.vacuum-paper-excerpt';
const wikipediaBlock = 'article,section,div,h1,h2,h3,h4,h5,h6,p,li,td,th,figcaption,caption,dt,dd,blockquote';

// Join neighboring text across ordinary inline formatting. Existing links,
// glossary controls, math, block boundaries, and language changes end a run.
function wikipediaTextRuns(root, defaultLanguage) {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
  const runs = [];
  let run;
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    if (node.nodeType === Node.ELEMENT_NODE) {
      if (node.matches(wikipediaExcluded)) run = undefined;
      continue;
    }
    const parent = node.parentElement;
    if (parent.closest(wikipediaExcluded)) continue;
    const block = parent.closest(wikipediaBlock) ?? root;
    const language = supportedLanguage(parent.closest('[lang]')?.lang) ?? defaultLanguage;
    if (!run || run.block !== block || run.language !== language) {
      run = {block, language, text: '', parts: []};
      runs.push(run);
    }
    run.parts.push({node, offset: run.text.length});
    run.text += node.data;
  }
  return runs;
}

function addWikipediaReferences(article, heading, defaultLanguage, page) {
  const physics = Object.hasOwn(physicsPaperExcerpts, page) || Object.values(physicsPaperExcerpts)
    .some(paper => page.startsWith(paper.prefix));
  for (const {block, language, text, parts} of [...wikipediaTextRuns(heading, defaultLanguage), ...wikipediaTextRuns(article, defaultLanguage)]) {
    const matches = [...text.matchAll(wikipediaPattern)].reverse();
    if (!matches.length) continue;
    // Compute context and DOM offsets before any of the text is replaced.
    const context = block.textContent;
    const ends = parts.map(({node, offset}) => offset + node.length);
    for (const {0: word, index} of matches) {
      const title = wikipediaTitle(word, {page, physics, context});
      const titles = wikipediaArticleEditions[title];
      if (!titles) continue;
      const end = index + word.length;
      const first = parts[ends.findIndex(offset => index < offset)];
      const last = parts[ends.findIndex(offset => end <= offset)];
      const range = document.createRange();
      range.setStart(first.node, index - first.offset);
      range.setEnd(last.node, end - last.offset);
      const anchor = createWikipediaReference(word, titles, language);
      anchor.replaceChildren(range.extractContents());
      range.insertNode(anchor);
    }
  }
}
