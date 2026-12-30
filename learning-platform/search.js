const bookSearchLabels = {
  en: {
    label: 'Search chapter titles, lesson text, and glossary entries', close: 'Close search',
    loading: 'Loading search index…', unavailable: 'Search could not load. Close Search and try again.',
    empty: 'No results found.', short: 'Enter at least two characters.', fallback: 'English text',
    count: (shown, total, format) => shown === total ? `${format(total)} ${total === 1 ? 'result' : 'results'}` : `Showing ${format(shown)} of ${format(total)} results`,
  },
  es: {
    label: 'Buscar títulos, texto de las lecciones y entradas del glosario', close: 'Cerrar la búsqueda',
    loading: 'Cargando el índice de búsqueda…', unavailable: 'No se pudo cargar la búsqueda. Ciérrala y vuelve a intentarlo.',
    empty: 'No se encontraron resultados.', short: 'Escribe al menos dos caracteres.', fallback: 'Texto en inglés',
    count: (shown, total, format) => shown === total ? `${format(total)} ${total === 1 ? 'resultado' : 'resultados'}` : `Se muestran ${format(shown)} de ${format(total)} resultados`,
  },
  ar: {
    label: 'ابحث في عناوين الفصول ونصوص الدروس ومداخل الفهرس المصطلحي', close: 'إغلاق البحث',
    loading: 'جارٍ تحميل فهرس البحث…', unavailable: 'تعذر تحميل البحث. أغلقه وحاول مرة أخرى.',
    empty: 'لم يُعثر على نتائج.', short: 'أدخل حرفين على الأقل.', fallback: 'نص بالإنجليزية',
    count: (shown, total, format) => shown === total ? `النتائج: ${format(total)}` : `عرض ${format(shown)} من ${format(total)} نتيجة`,
  },
};

const searchDialog = $('search-dialog');
const searchQuery = $('search-query');
const searchStatus = $('search-status');
const searchResults = $('search-results');
const searchResultLimit = 30;
let searchIndexLoad;
let searchDocuments;
let searchCatalog;
let searchLanguage;

function normalizeSearch(text) {
  return text.normalize('NFKD').toLowerCase().replace(/[\p{M}ـ]/gu, '')
    .replace(/ى/g, 'ي').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
}

function loadSearchIndex() {
  if (searchIndexLoad) return searchIndexLoad;
  searchIndexLoad = new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = 'search-index.js';
    script.onload = () => {
      if (!Array.isArray(globalThis.bookSearchIndex)) return reject(new Error('Invalid search index'));
      searchDocuments = globalThis.bookSearchIndex.map(([id, depth, language, text, views]) =>
        ({id, depth, language, text, views, normalized: ' ' + normalizeSearch(text) + ' '}));
      resolve();
    };
    script.onerror = reject;
    document.head.append(script);
  }).catch(error => {
    searchIndexLoad = undefined;
    throw error;
  });
  return searchIndexLoad;
}

function createSearchCatalog(language) {
  const locale = locales[language];
  const catalog = new Map(pages.map(({id, part}) => {
    const title = pageText(id, language);
    const original = pageText(id, 'en');
    const section = part ? (locale.parts[part] ?? part) : '';
    const names = [title.title, original.title];
    // The physics sections use “Overview” as their entry title.
    if (part && Object.hasOwn(physicsOutlines, id)) names.push(section, part);
    return [id, {
      title: title.title, language: title.language, section, names: names.map(normalizeSearch),
      depth: id === 'glossary' || id === 'introduction' ? '' : 'overview',
    }];
  }));
  for (const [id, term] of Object.entries(glossaryTerms)) {
    const localized = glossaryTermText(id, language);
    const aliases = new Map(term.locales.en.aliases.map(text => [text, {text, language: 'en', view: 'en'}]));
    for (const text of localized.aliases) aliases.set(text, {text, language: term.locales[language] ? language : 'en', view: language});
    catalog.set(glossaryPrefix + id, {
      title: localized.name, language: localized.language, section: locale.titles.glossary,
      names: [localized.name, term.locales.en.name].map(normalizeSearch),
      aliases: [...aliases.values()].map(alias => ({...alias, normalized: normalizeSearch(alias.text)})), depth: '',
    });
  }
  return catalog;
}

function searchWeight(normalized, phrase, words) {
  if (normalized.includes(' ' + phrase + ' ')) return 3;
  return words.every(word => normalized.includes(' ' + word)) ? 1 : 0;
}

function searchExcerpt(text, phrase, words) {
  if (!text) return '';
  const paragraphs = text.split('\n');
  let paragraph = paragraphs[0];
  let best = 0;
  for (const candidate of paragraphs) {
    const normalized = ' ' + normalizeSearch(candidate) + ' ';
    const score = normalized.includes(' ' + phrase + ' ') ? words.length + 1 :
      words.filter(word => normalized.includes(' ' + word)).length;
    if (score > best) {
      best = score;
      paragraph = candidate;
    }
  }
  const tokens = paragraph.split(/\s+/);
  const firstMatch = tokens.findIndex(token => words.some(word => normalizeSearch(token).startsWith(word)));
  const start = Math.max(0, firstMatch - 5);
  const excerpt = tokens.slice(start, start + 25).join(' ');
  return (start ? '… ' : '') + excerpt + (start + 25 < tokens.length ? ' …' : '');
}

function findBookResults(phrase, language) {
  const words = [...new Set(phrase.split(' '))];
  const results = new Map();
  const titleWeights = new Map();
  for (const [id, entry] of searchCatalog) {
    const weight = Math.max(...entry.names.map(name => name === phrase ? 47 : searchWeight(' ' + name + ' ', phrase, words) * 10));
    const key = id + '/' + entry.depth;
    if (weight) {
      titleWeights.set(id, weight);
      results.set(key, {id, depth: entry.depth, score: weight});
      continue;
    }
    for (const alias of entry.aliases ?? []) {
      const score = alias.normalized === phrase ? 40 : searchWeight(' ' + alias.normalized + ' ', phrase, words);
      if (score > (results.get(key)?.score ?? 0)) {
        results.set(key, {id, depth: entry.depth, alias, language: alias.language, views: [alias.view], score});
      }
    }
  }

  for (const record of searchDocuments) {
    if (record.language !== language && record.language !== 'en') continue;
    const entry = searchCatalog.get(record.id);
    if (!entry) continue;
    const key = record.id + '/' + record.depth;
    const previous = results.get(key);
    const titleWeight = record.depth === entry.depth ? (titleWeights.get(record.id) ?? 0) : 0;
    const weight = searchWeight(record.normalized, phrase, words);
    if (!weight) continue;
    const score = titleWeight + weight * 6 + (record.language === language ? 5 : 0);
    if (!previous || score > previous.score) {
      results.set(key, {...record, score});
    }
  }
  return {words, results: [...results.values()].sort((a, b) => b.score - a.score)};
}

function renderSearchResults() {
  const language = searchLanguage;
  const labels = bookSearchLabels[language];
  searchResults.replaceChildren();
  const phrase = normalizeSearch(searchQuery.value);
  if (!phrase) {
    searchStatus.textContent = '';
    return;
  }
  if (phrase.replaceAll(' ', '').length < 2) {
    searchStatus.textContent = labels.short;
    return;
  }
  if (!searchDocuments) return;
  const {words, results} = findBookResults(phrase, language);
  const shown = results.slice(0, searchResultLimit);
  const number = new Intl.NumberFormat(language);
  searchStatus.textContent = shown.length ? labels.count(shown.length, results.length, number.format) : labels.empty;
  for (const result of shown) {
    const entry = searchCatalog.get(result.id);
    const item = document.createElement('li');
    const viewLanguage = !result.views || result.views.includes(language) ? language : result.views[0];
    const target = link('', route(viewLanguage, result.id, result.depth));
    const title = document.createElement('strong');
    title.textContent = entry.title;
    title.lang = entry.language;
    title.dir = locales[entry.language].dir;
    const metadata = document.createElement('span');
    metadata.className = 'search-meta';
    const depthIndex = uiKeys.indexOf(result.depth);
    const depthLabel = result.id === 'conclusion' && result.depth === 'application'
      ? conclusion[language].argumentLabel : locales[language].ui[depthIndex];
    metadata.textContent = [entry.section, depthLabel,
      (result.language ?? entry.language) === 'en' && language !== 'en' ? labels.fallback : '']
      .filter(Boolean).join(' · ');
    target.append(title);
    if (metadata.textContent) target.append(metadata);
    if (result.alias) {
      const detail = document.createElement('span');
      detail.className = 'search-excerpt';
      const alias = document.createElement('bdi');
      alias.lang = result.alias.language;
      alias.textContent = result.alias.text;
      detail.append(glossaryLabels[language].aliases + ' ', alias);
      target.append(detail);
    } else if (result.text) {
      const excerpt = document.createElement('span');
      excerpt.className = 'search-excerpt';
      excerpt.textContent = searchExcerpt(result.text, phrase, words);
      excerpt.lang = result.language;
      excerpt.dir = locales[result.language].dir;
      target.append(excerpt);
    }
    item.append(target);
    searchResults.append(item);
  }
}

$('search').addEventListener('click', async () => {
  const {language} = readRoute();
  const labels = bookSearchLabels[language];
  searchLanguage = language;
  searchCatalog = createSearchCatalog(language);
  searchDialog.lang = language;
  searchDialog.dir = locales[language].dir;
  $('search-title').textContent = $('search').textContent;
  $('search-label').textContent = labels.label;
  $('search-close').setAttribute('aria-label', labels.close);
  if (mobileOpen) {
    mobileOpen = false;
    syncContents();
  }
  searchDialog.showModal();
  searchQuery.select();
  if (!searchDocuments) searchStatus.textContent = labels.loading;
  try {
    await loadSearchIndex();
    if (searchDialog.open) renderSearchResults();
  } catch {
    if (searchDialog.open) searchStatus.textContent = bookSearchLabels[searchLanguage].unavailable;
  }
});

searchQuery.addEventListener('input', () => {
  if (searchDocuments) renderSearchResults();
});
searchQuery.addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.isComposing) searchResults.querySelector('a')?.click();
});
searchDialog.addEventListener('keydown', event => {
  if (event.key !== 'Escape' || event.isComposing) return;
  event.preventDefault();
  searchDialog.close();
});
$('search-close').addEventListener('click', () => searchDialog.close());
window.addEventListener('hashchange', () => {
  if (searchDialog.open) searchDialog.close();
});
searchResults.addEventListener('click', event => {
  const target = event.target.closest('a');
  if (!target || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  searchDialog.close();
  const focusResult = () => {
    window.scrollTo(0, 0);
    ($('page-title').hidden ? document.querySelector('.begin-reading') : $('page-title')).focus({preventScroll: true});
  };
  if (target.hash === location.hash) focusResult();
  else window.addEventListener('hashchange', focusResult, {once: true});
});
