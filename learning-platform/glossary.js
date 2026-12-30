const glossaryTerms = {
  margin: {
    definitions: [
      {
        source: 'Persistence Mechanics: Architecture, Dynamics, and the Operational Action',
        file: 'Persistence_Mechanics.pdf',
        page: 2,
        text: 'The reserves and operating tolerances that allow the system to absorb disturbances without leaving its viable range.',
      },
      {
        source: 'Persistence Mechanics · Elaborated',
        file: 'Persistence_Mechanics_Elaborated.pdf',
        page: 3,
        text: 'The minimum energy required to survive randomness',
      },
      {
        source: 'Persistence Mechanics · Elaborated',
        file: 'Persistence_Mechanics_Elaborated.pdf',
        page: 5,
        text: "Before a system can act, it must simply be. This is the fixed energy cost of maintaining the system's boundary and minimum viable structure against vacuum noise (entropy). Even a system doing nothing burns energy just to remain distinct from the environment.",
      },
      {
        source: 'Persistence Mechanics · Elaborated',
        file: 'Persistence_Mechanics_Elaborated.pdf',
        page: 38,
        text: 'Margin (MAR) represents the Thermodynamic Floor.',
      },
      {
        source: 'Persistence Mechanics · Elaborated',
        file: 'Persistence_Mechanics_Elaborated.pdf',
        page: 38,
        text: [
          'To persist, a system must fund two distinct forms of margin:',
          '1. The Resolution Floor (The Ante) This is the fixed metabolic cost of maintaining a distinct identity. Even a company with zero customers and zero revenue burns cash (Legal fees, server costs, mental load) just to exist as a legal entity.',
          '2. The Resilience Buffer (The Reserves) This is the energy held above the floor to absorb shocks.',
        ],
      },
      {
        source: 'Persistence Mechanics · Elaborated',
        file: 'Persistence_Mechanics_Elaborated.pdf',
        page: 48,
        text: `The Margin is the system's reserve capacity, its buffer against the unknown. It is the fuel tank beyond what's needed for today's operations, the redundant organs that seem "inefficient," the cash reserves that earn no immediate return.`,
      },
      {
        source: 'Persistence Mechanics of the Quantum Vacuum I',
        file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_I_human.pdf',
        page: 2,
        text: 'Margin bounds the reserves against variance.',
      },
      {
        source: 'Persistence Mechanics of the Quantum Vacuum I',
        file: 'Persistence_Mechanics_of_the_Quantum_Vacuum_I_human.pdf',
        page: 11,
        text: 'Margin contributes an Open-Loop Structural Cost that prevents stochastic fragility. It is the resolution threshold that buffers the signal against geometric noise.',
      },
    ],
    locales: {
      en: {name: 'Margin', forms: ['margin'], aliases: ['MAR', 'ℳ']},
      es: {
        name: 'Margen',
        forms: ['margen'],
        aliases: [],
        short: 'Las reservas y tolerancias operativas que permiten al sistema absorber perturbaciones sin salir de su rango viable.',
      },
      ar: {
        name: 'الهامش',
        forms: ['الهامش', 'هامش', 'بالهامش', 'والهامش', 'وهامش', 'للهامش'],
        aliases: [],
        short: 'الاحتياطيات وحدود التحمّل التشغيلي التي تتيح للنظام امتصاص الاضطرابات مع البقاء ضمن نطاقه القابل للاستمرار.',
      },
    },
  },
};

for (const [sourceKey, definitions] of Object.entries(glossaryDefinitions)) {
  const [source, file] = glossarySources[sourceKey];
  for (const [name, page, text, aliases = []] of definitions) {
    const id = name.toLowerCase().replace(/[^a-z0-9]+/g, '-');
    const term = glossaryTerms[id] ??= {definitions: [], locales: {en: {name, forms: [name], aliases: []}}};
    term.locales.en.aliases.push(...aliases);
    term.definitions.push({source, file, page, text, paraphrase: true});
  }
}

const localizedPillars = {
  capacity: [
    'Los recursos y la infraestructura con los que el sistema conserva su organización y realiza sus operaciones.',
    'الموارد والبنية التحتية التي يستخدمها النظام للحفاظ على تنظيمه وتنفيذ عملياته.',
  ],
  map: [
    'La organización o representación que conserva las distinciones necesarias para identificar el sistema y guiar su funcionamiento.',
    'التنظيم أو التمثيل الذي يحفظ الفروق اللازمة لتحديد هوية النظام وتوجيه عمله.',
  ],
  protocol: [
    'Los mecanismos con los que las partes intercambian información, coordinan sus cambios de estado y conservan las distinciones pertinentes.',
    'الآليات التي تتبادل بها الأجزاء المعلومات وتنسق تغيرات حالاتها وتحفظ الفروق ذات الصلة.',
  ],
  governor: [
    'Las restricciones activas o pasivas que mantienen las transiciones del sistema dentro de sus límites viables.',
    'القيود النشطة أو السلبية التي تُبقي انتقالات النظام ضمن حدوده القابلة للاستمرار.',
  ],
  toll: [
    'Los recursos y el tiempo necesarios para efectuar una transición de estado.',
    'الموارد والوقت اللازمان لإجراء انتقال من حالة إلى أخرى.',
  ],
};
const arabicPillarForms = {
  capacity: ['سعة', 'والسعة', 'بالسعة', 'للسعة'],
  map: ['خريطة', 'والخريطة', 'بالخريطة', 'للخريطة'],
  protocol: ['بروتوكول', 'والبروتوكول', 'بالبروتوكول', 'للبروتوكول'],
  governor: ['ضابط', 'والضابط', 'بالضابط', 'للضابط'],
  toll: ['كلفة', 'والكلفة', 'بالكلفة', 'للكلفة'],
};
for (const [index, [id, summaries]] of Object.entries(localizedPillars).entries()) {
  for (const [offset, language] of ['es', 'ar'].entries()) {
    const name = pillarGlossary[language][index];
    const forms = language === 'ar' ? [name, ...arabicPillarForms[id]] : [name];
    glossaryTerms[id].locales[language] = {name, forms, aliases: [], short: summaries[offset]};
  }
}

const glossaryLabels = {
  en: {filter: 'Filter terms', empty: 'No matching terms.', full: 'Full glossary entry', back: 'Glossary index', sources: 'Definitions and sources', paraphrase: 'Paraphrase', aliases: 'Also called', page: 'p.'},
  es: {filter: 'Filtrar términos', empty: 'No hay términos que coincidan.', full: 'Entrada completa del glosario', back: 'Índice del glosario', sources: 'Definiciones y fuentes', paraphrase: 'Paráfrasis', aliases: 'También se denomina', page: 'p.'},
  ar: {filter: 'تصفية المصطلحات', empty: 'لا توجد مصطلحات مطابقة.', full: 'مدخل المصطلح الكامل', back: 'فهرس المصطلحات', sources: 'التعريفات والمصادر', paraphrase: 'إعادة صياغة', aliases: 'يُسمّى أيضًا', page: 'ص.'},
};

const glossaryPrefix = 'glossary-';
const glossaryLocalFiles = new Set(['foundation', 'elaborated', 'vacuum'].map(key => glossarySources[key][1]));
let glossaryOrigin;

function glossaryTermId(pageId) {
  const id = pageId?.startsWith(glossaryPrefix) ? pageId.slice(glossaryPrefix.length) : '';
  return Object.hasOwn(glossaryTerms, id) ? id : undefined;
}

function glossaryTermText(id, language) {
  const term = glossaryTerms[id];
  const translation = term.locales[language];
  return {
    ...(translation ?? term.locales.en),
    short: translation?.short ?? term.definitions[0].text,
    language: translation?.short ? language : 'en',
  };
}

function createGlossaryPage(id, language) {
  const make = (tag, text = '') => Object.assign(document.createElement(tag), {textContent: text});
  const root = make('div');
  root.className = 'glossary-page';
  const labels = glossaryLabels[language];
  if (id) {
    const intro = make('p');
    intro.append(link(labels.back, route(language, 'glossary')));
    root.append(intro);
    const term = glossaryTerms[id];
    const translation = term.locales[language] ?? term.locales.en;
    if (translation.short) root.append(make('p', translation.short));
    if (translation.aliases.length) {
      const aliases = make('bdi', translation.aliases.join(' · '));
      aliases.lang = term.locales[language] ? language : 'en';
      const line = make('p', labels.aliases + ' ');
      line.append(aliases);
      root.append(line);
    }
    root.append(make('h2', labels.sources));
    for (const definition of term.definitions) {
      const figure = make('figure');
      figure.className = 'glossary-quote';
      const quote = make(definition.paraphrase ? 'div' : 'blockquote');
      quote.lang = 'en';
      quote.dir = 'ltr';
      quote.append(...[definition.text].flat().map(paragraph => make('p', paragraph)));
      const citation = make('figcaption');
      const local = glossaryLocalFiles.has(definition.file);
      const source = link(definition.source, (local ? 'sources/' : '../') + definition.file + '#page=' + definition.page);
      source.lang = 'en';
      source.dir = 'ltr';
      const page = new Intl.NumberFormat(language).format(definition.page);
      citation.append(source, ' · ' + labels.page + ' ' + page);
      if (definition.paraphrase) citation.append(' · ' + labels.paraphrase);
      figure.append(quote, citation);
      root.append(figure);
    }
    return root;
  }

  const label = make('label', labels.filter);
  const filter = make('input');
  filter.type = 'search';
  label.append(filter);
  const list = make('ul');
  const empty = make('p', labels.empty);
  empty.setAttribute('role', 'status');
  const normalized = text => text.normalize('NFD').replace(/\p{M}/gu, '').toLocaleLowerCase(language);
  const entries = Object.entries(glossaryTerms).map(([key, term]) => {
    const translation = glossaryTermText(key, language);
    const item = make('li');
    const entryLink = link(translation.name, route(language, glossaryPrefix + key));
    entryLink.lang = translation.language;
    entryLink.dir = locales[translation.language].dir;
    item.append(entryLink);
    const names = [translation.name, ...translation.aliases, term.locales.en.name, ...term.locales.en.aliases];
    return {name: translation.name, item, lookup: names.map(normalized)};
  }).sort((a, b) => a.name.localeCompare(b.name, language));
  list.append(...entries.map(entry => entry.item));
  filter.addEventListener('input', () => {
    const query = normalized(filter.value.trim());
    for (const {item, lookup} of entries) item.hidden = !lookup.some(name => name.includes(query));
    empty.hidden = entries.some(({item}) => !item.hidden);
  });
  empty.hidden = entries.length > 0;
  root.append(label, list, empty);
  return root;
}

// Common words with a capitalized technical sense in the book. Acronyms are
// case-sensitive as well, so a limit described as a “cap” stays ordinary prose.
const glossaryCapitalized = new Set([
  'Capacity', 'Map', 'Protocol', 'Governor', 'Toll', 'Vessel', 'Finiteness', 'Conservation',
  'Causality', 'Provision', 'Defense', 'Genesis', 'Expansion', 'Stasis', 'Collapse',
  'Decoherence', 'Divergence', 'Dissolution', 'Escalation', 'Fragility', 'Starvation',
  'Capacidad', 'Mapa', 'Protocolo', 'Gobernador', 'Coste',
]);
const glossaryNormalize = value => value.normalize('NFC').toLowerCase()
  .replace(/\p{M}/gu, '').replace(/[‐‑‒–—−]/g, '-').replace(/\s+/g, ' ');

const glossaryMatchers = Object.fromEntries(Object.keys(locales).map(locale => {
  const forms = new Map();
  for (const [id, term] of Object.entries(glossaryTerms)) {
    const translation = term.locales[locale];
    if (!translation) continue;
    const aliases = translation.aliases.filter(alias =>
      alias.includes(' ') || /^[A-Z]{2,}$/.test(alias) || alias === 'Vessel');
    for (const form of [...translation.forms, ...aliases]) {
      const key = glossaryNormalize(form);
      // A canonical term takes precedence over the same form listed as an alias.
      if (!forms.has(key) || form === translation.name) forms.set(key, {id, form});
    }
  }
  const alternatives = [...forms.keys()].sort((a, b) => b.length - a.length).map(form => form
    .replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
    .replace(/-/g, '[-‐‑‒–—−]')
    .replace(/ /g, '\\s+')
    .replace(/\p{Script=Arabic}/gu, '$&\\p{M}*'));
  const pattern = new RegExp('(?<![\\p{L}\\p{N}\\p{M}_])(?:' + alternatives.join('|') + ')(?![\\p{L}\\p{N}\\p{M}_])', 'giu');
  return [locale, {pattern, forms}];
}));

function addGlossaryTriggers(article, language, heading) {
  const cards = [];
  const excluded = 'a,button,select,input,textarea,svg,math,code,pre,script,style,[aria-hidden="true"],[aria-live],[role="status"],.vacuum-paper-excerpt';
  // Collect the original text nodes before inserting buttons or cards.
  const nodes = [];
  for (const root of [heading, article]) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) nodes.push(node);
  }
  for (const node of nodes) {
    const parent = node.parentElement;
    if (!parent || parent.closest(excluded)) continue;
    const locale = parent.closest('[lang]')?.lang || language;
    const matcher = glossaryMatchers[locale];
    if (!matcher) continue;
    const content = document.createDocumentFragment();
    let end = 0;
    for (const match of node.data.matchAll(matcher.pattern)) {
      const word = match[0];
      const {id, form} = matcher.forms.get(glossaryNormalize(word));
      if ((glossaryCapitalized.has(form) || /^[A-Z]{2,}$/.test(form)) && word !== form) continue;
      const {trigger, card} = createGlossaryTrigger(id, word, language, cards.length);
      content.append(node.data.slice(end, match.index), trigger);
      cards.push(card);
      end = match.index + word.length;
    }
    if (end) {
      content.append(node.data.slice(end));
      node.replaceWith(content);
    }
  }
  article.append(...cards);
}

function createGlossaryTrigger(id, word, language, index) {
  const term = glossaryTermText(id, language);
  const trigger = document.createElement('button');
  trigger.type = 'button';
  trigger.className = 'glossary-trigger';
  trigger.dataset.term = id;
  trigger.id = 'glossary-trigger-' + index;
  trigger.textContent = word;
  const card = document.createElement('div');
  card.className = 'glossary-popover';
  card.id = 'glossary-popover-' + index;
  card.setAttribute('popover', 'auto');
  trigger.setAttribute('popovertarget', card.id);
  const heading = document.createElement('strong');
  heading.textContent = term.name;
  heading.id = card.id + '-label';
  card.setAttribute('role', 'group');
  card.setAttribute('aria-labelledby', heading.id);
  const definition = document.createElement('p');
  definition.textContent = term.short;
  definition.lang = term.language;
  definition.dir = locales[term.language].dir;
  const full = link(glossaryLabels[language].full, route(language, glossaryPrefix + id));
  full.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    glossaryOrigin = {hash: location.hash, y: window.scrollY, triggerId: trigger.id};
  });
  card.lang = language;
  card.dir = locales[language].dir;
  card.append(heading, definition, full);
  card.addEventListener('beforetoggle', event => {
    if (event.newState === 'open') positionTermPopover(card, trigger);
  });
  return {trigger, card};
}

function positionTermPopover(card, trigger) {
  const rect = trigger.getBoundingClientRect();
  const header = document.querySelector('.masthead').getBoundingClientRect().bottom;
  const width = Math.min(320, window.innerWidth - 24);
  const left = card.dir === 'rtl' ? rect.right - width : rect.left;
  const above = rect.top - header - 20;
  const below = window.innerHeight - rect.bottom - 20;
  const opensBelow = below >= 160 || below >= above;
  card.style.width = width + 'px';
  card.style.left = Math.max(12, Math.min(left, window.innerWidth - width - 12)) + 'px';
  card.style.top = opensBelow ? rect.bottom + 8 + 'px' : 'auto';
  card.style.bottom = opensBelow ? 'auto' : window.innerHeight - rect.top + 8 + 'px';
  card.style.maxHeight = Math.max(60, opensBelow ? below : above) + 'px';
}

function restoreGlossaryOrigin(previousPage) {
  if (!glossaryTermId(previousPage) || glossaryOrigin?.hash !== location.hash) return false;
  const {y, triggerId} = glossaryOrigin;
  glossaryOrigin = undefined;
  document.getElementById(triggerId)?.focus({preventScroll: true});
  window.scrollTo(0, y);
  return true;
}
