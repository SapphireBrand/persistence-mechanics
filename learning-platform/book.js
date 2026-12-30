const depths = ['overview', 'application', 'formal'];
const uiKeys = ['brand', 'contents', 'hide', 'close', 'search', 'language', 'tools', 'tree', 'depths', 'pagination', ...depths];
const preferenceKey = 'persistence-mechanics-language';

function supportedLanguage(tag) {
  const code = tag?.toLowerCase().split('-')[0];
  return Object.hasOwn(locales, code) ? code : undefined;
}
function savedLanguage() {
  try { return supportedLanguage(localStorage.getItem(preferenceKey)); }
  catch { return undefined; }
}
function route(language, id, depth) {
  const tab = id === 'conclusion' && depth === 'application' ? 'argument' : depth;
  return '#' + [language, id, tab].filter(Boolean).join('/');
}
function readRoute() {
  const segments = location.hash.slice(1).split('/');
  const explicit = Object.hasOwn(locales, segments[0]) ? segments.shift() : undefined;
  const language = explicit ?? savedLanguage() ??
    (navigator.languages ?? [navigator.language]).map(supportedLanguage).find(Boolean) ?? 'en';
  const [id, requestedDepth] = segments;
  const depth = id === 'conclusion' && requestedDepth === 'argument' ? 'application' : requestedDepth;
  const term = glossaryTermId(id);
  return {
    language,
    page: term ? {id} : pages.find(item => item.id === id) ?? pages[0],
    depth: depths.includes(depth) ? depth : 'overview',
  };
}
function pageText(id, language) {
  const locale = locales[language];
  const term = glossaryTermId(id);
  if (term) {
    return {title: glossaryTermText(term, language).name, content: locale.placeholder, language, dir: locale.dir};
  }
  // A finished page supplies all three depths. Prototype pages use localized placeholders.
  const sourceContent = english.content?.[id];
  const content = locale.content?.[id] ?? (sourceContent ? null : locale.placeholder);
  if (locale.titles[id] && depths.every(depth => content?.[depth]?.length)) {
    return {title: locale.titles[id], content, language, dir: locale.dir};
  }
  return {title: english.titles[id], content: sourceContent ?? english.placeholder, language: 'en', dir: 'ltr'};
}

const $ = id => document.getElementById(id);
const link = (label, href) => Object.assign(document.createElement('a'), {textContent: label, href});
const mobile = matchMedia('(max-width: 740px)');
let desktopOpen = true;
let mobileOpen = false;
let currentPage;
let activeIntro;
let activeTank;
const treeLinks = new Map();
const partLabels = new Map();
for (const [code, locale] of Object.entries(locales)) {
  const option = new Option(locale.name, code);
  option.lang = code;
  option.dir = locale.dir;
  $('language').append(option);
}
$('language').addEventListener('change', () => {
  const {page, depth} = readRoute();
  const language = $('language').value;
  try { localStorage.setItem(preferenceKey, language); }
  catch { /* The URL still preserves the choice for this visit. */ }
  location.hash = route(language, page.id, depth);
});
function buildContents(entries, parent, groupName) {
  for (const [id, value] of entries) {
    if (Array.isArray(value)) {
      const branch = document.createElement('details');
      branch.setAttribute('name', groupName);
      const summary = document.createElement('summary');
      partLabels.set(id, summary);
      branch.append(summary);
      buildContents(value, branch, 'book-contents-' + id);
      parent.append(branch);
    } else {
      const item = link('', '#' + id);
      item.addEventListener('click', () => {
        if (mobile.matches) {
          mobileOpen = false;
          syncContents();
          $('page-title').focus();
        }
      });
      treeLinks.set(id, item);
      parent.append(item);
    }
  }
}
buildContents(catalog, $('tree'), 'book-contents');

function syncContents() {
  const open = mobile.matches ? mobileOpen : desktopOpen;
  document.body.dataset.contents = open ? 'open' : 'closed';
  $('show-contents').setAttribute('aria-expanded', String(open));
  $('backdrop').hidden = !(mobile.matches && open);
  $('reader').inert = mobile.matches && open;
}
function hideContents() {
  if (mobile.matches) mobileOpen = false;
  else desktopOpen = false;
  syncContents();
  $('show-contents').focus();
}
$('show-contents').addEventListener('click', () => {
  if (mobile.matches && mobileOpen) return hideContents();
  if (mobile.matches) mobileOpen = true;
  else desktopOpen = true;
  syncContents();
  $('hide-contents').focus();
});
$('hide-contents').addEventListener('click', hideContents);
$('backdrop').addEventListener('click', hideContents);
mobile.addEventListener('change', () => { mobileOpen = false; syncContents(); });
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && mobileOpen) hideContents();
});

function render({indexing = false} = {}) {
  activeTank?.dispose();
  activeTank = undefined;
  activeIntro?.dispose();
  activeIntro = undefined;
  const {language, page, depth} = readRoute();
  const locale = locales[language];
  const ui = Object.fromEntries(uiKeys.map((key, index) => [key, locale.ui[index]]));
  const chapter = pageText(page.id, language);
  const landing = page.id === pages[0].id;
  const term = glossaryTermId(page.id);
  const glossary = page.id === 'glossary' || Boolean(term);
  document.body.dataset.landing = String(landing);
  $('page-title').hidden = landing;
  $('depths').hidden = landing || glossary;
  $('pagination').hidden = landing || glossary;
  syncContents();
  const hadDepthFocus = $('depths').contains(document.activeElement);
  document.documentElement.lang = language;
  document.documentElement.dir = locale.dir;
  $('language').value = language;
  $('brand-text').textContent = ui.brand;
  $('brand-text').parentElement.href = route(language, pages[0].id);
  $('show-label').textContent = ui.contents;
  $('contents-title').textContent = ui.contents;
  $('search').textContent = ui.search;
  for (const [id, label] of Object.entries({
    'hide-contents': ui.hide, backdrop: ui.close, language: ui.language, tools: ui.tools,
    tree: ui.tree, depths: ui.depths, pagination: ui.pagination,
  })) $(id).setAttribute('aria-label', label);
  $('hide-contents').title = ui.hide;
  for (const [part, summary] of partLabels) summary.textContent = locale.parts[part] ?? part;
  $('part').hidden = !page.part;
  $('part').textContent = locales[chapter.language].parts[page.part] ?? page.part ?? '';
  for (const id of ['part', 'page-title', 'page-content']) {
    $(id).lang = chapter.language;
    $(id).dir = chapter.dir;
  }
  $('page-title').textContent = chapter.title;
  document.title = chapter.title + ' · ' + ui.brand;
  for (const [id, item] of treeLinks) {
    const title = pageText(id, language);
    item.textContent = title.title;
    item.lang = title.language;
    item.dir = title.dir;
    item.href = route(language, id);
    item.removeAttribute('aria-current');
  }
  const selected = treeLinks.get(term ? 'glossary' : page.id);
  selected.setAttribute('aria-current', term ? 'location' : 'page');
  if (currentPage !== page.id) {
    for (let branch = selected.closest('details'); branch; branch = branch.parentElement.closest('details')) {
      branch.open = true;
    }
  }
  $('depths').replaceChildren(...depths.map(name => {
    const label = page.id === 'conclusion' && name === 'application'
      ? conclusion[language].argumentLabel : ui[name];
    const item = link(label, route(language, page.id, name));
    if (name === depth) item.setAttribute('aria-current', 'page');
    return item;
  }));
  $('page-content').replaceChildren(...chapter.content[depth].map(text => {
    const p = document.createElement('p');
    p.textContent = text;
    return p;
  }));
  if (page.id === 'conclusion' && depth === 'formal') {
    const {repositoryLabel, workflowLabel} = conclusion[chapter.language];
    for (const [label, href] of [
      [repositoryLabel, 'https://github.com/meta-r0ze/physicslib'],
      [workflowLabel, 'https://metamagic.substack.com/p/beyond-the-proof-dump-lean-specs'],
    ]) {
      const p = document.createElement('p');
      p.append(link(label, href));
      $('page-content').append(p);
    }
  }
  const index = pages.indexOf(page);
  const previous = pages[index - 1];
  const next = index >= 0 ? pages[index + 1] : undefined;
  function pageLink(target, arrow, before) {
    if (!target) return document.createElement('span');
    const title = pageText(target.id, language);
    const item = link('', route(language, target.id));
    const name = document.createElement('bdi');
    name.textContent = title.title;
    name.lang = title.language;
    name.dir = title.dir;
    item.append(...(before ? [arrow + ' ', name] : [name, ' ' + arrow]));
    return item;
  }
  $('pagination').replaceChildren(
    pageLink(previous, locale.dir === 'rtl' ? '→' : '←', true),
    pageLink(next, locale.dir === 'rtl' ? '←' : '→', false)
  );
  if (page.id === 'balloons' && depth === 'overview') {
    activeTank = createBalloonLesson(chapter.language);
    $('page-content').replaceChildren(activeTank.node);
  }
  if (page.id === 'balloons' && depth === 'application') {
    $('page-content').replaceChildren(createBalloonApplication(chapter.language));
  }
  if (page.id === 'balloons' && depth === 'formal') {
    $('page-content').replaceChildren(createBalloonFormal(chapter.language));
  }
  if (page.id === 'water-tank' && depth === 'overview') {
    activeTank = createWaterTankLesson(chapter.language);
    $('page-content').replaceChildren(activeTank.node);
  }
  if (page.id === 'water-tank' && depth === 'application') {
    activeTank = createTankDesign(chapter.language);
    $('page-content').replaceChildren(activeTank.node);
  }
  if (page.id === 'water-tank' && depth === 'formal') {
    $('page-content').replaceChildren(createTankFormal(chapter.language));
  }
  if (page.id === 'pump-outage' && depth === 'overview') {
    $('page-content').append(createMarginComparison(chapter.language));
  }
  if (page.id === 'library' && depth === 'overview') {
    $('page-content').append(createLibraryComparison(chapter.language));
  }
  if (page.id === 'recipe' && depth === 'overview') {
    $('page-content').append(createRecipeHandoff(chapter.language));
  }
  if (page.id === 'recipe' && depth === 'application') {
    const source = document.createElement('p');
    source.append(link(recipeLesson[chapter.language].source, 'https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf'));
    $('page-content').append(source);
  }
  if (page.id === 'pond' && depth === 'overview') {
    $('page-content').append(createPondSeason(chapter.language));
  }
  if (page.id === 'pond' && depth === 'application') {
    const source = document.createElement('p');
    source.append(link(pondLesson[chapter.language].source, 'https://www.epa.gov/acidrain/acid-rain-program'));
    $('page-content').append(source);
  }
  if (page.id === 'cistern' && depth === 'overview') {
    $('page-content').append(createCisternComparison(chapter.language));
  }
  if (page.id === 'cistern' && depth === 'application') {
    const source = document.createElement('p');
    source.append(link(cisternLesson[chapter.language].source,
      'https://www.nrc.gov/regulations-legislation/fact-sheets-brochures/backgrounder-on-the-three-mile-island-accident'));
    $('page-content').append(source);
  }
  if (page.id === 'helium') {
    $('page-content').append(createHeliumFigure(chapter.language, depth));
  }
  if (page.id === 'water-molecule') {
    $('page-content').append(createWaterMoleculeFigure(chapter.language, depth));
  }
  if (page.id === 'enzyme') {
    $('page-content').append(createEnzymeFigure(chapter.language, depth));
  }
  if (page.id === 'dna') {
    $('page-content').append(createDnaFigure(chapter.language, depth));
  }
  if (page.id === 'virus') {
    $('page-content').append(createVirusFigure(chapter.language, depth));
  }
  if (page.id === 'cell') {
    $('page-content').append(createCellFigure(chapter.language, depth));
  }
  if (page.id === 'spirogyra') {
    $('page-content').append(createSpirogyraFigure(chapter.language, depth));
  }
  if (page.id === 'bean-seedling') {
    $('page-content').append(createBeanFigure(chapter.language, depth));
  }
  if (page.id === 'human') {
    $('page-content').append(createHumanFigure(chapter.language, depth));
  }
  if (page.id === 'bakery') {
    $('page-content').append(createBakeryFigure(chapter.language, depth));
  }
  if (page.id === 'bakery-business') {
    $('page-content').append(createBakeryBusinessFigure(chapter.language, depth));
  }
  if (page.id === 'town') {
    $('page-content').append(createTownFigure(chapter.language, depth));
  }
  if (page.id === 'civic-architecture') {
    $('page-content').append(createCivicFigure(chapter.language, depth));
  }
  if (page.id === 'global-shipping') {
    $('page-content').append(createShippingFigure(chapter.language, depth));
  }
  if (page.id === 'solar-system') {
    $('page-content').append(createSolarSystemFigure(chapter.language, depth));
  }
  if (page.id === 'san-gimignano') {
    $('page-content').append(createSanGimignanoFigure(chapter.language, depth));
  }
  if (page.id === 'bus-stop') {
    $('page-content').append(createBusStopFigure(chapter.language, depth));
  }
  if (page.id === 'black-monday') {
    $('page-content').append(createBlackMondayFigure(chapter.language, depth));
  }
  if (page.id === 'wamu') {
    $('page-content').append(createWamuFigure(chapter.language, depth));
  }
  if (page.id === 'amtrak') {
    $('page-content').append(createAmtrakFigure(chapter.language, depth));
  }
  if (page.id === 'refrigerator') {
    $('page-content').append(createRefrigeratorFigure(chapter.language, depth));
  }
  if (page.id === 'choir') {
    $('page-content').append(createChoirFigure(chapter.language, depth));
  }
  if (page.id === 'second-shock' && depth !== 'formal') {
    $('page-content').append(createSecondShockFigure(chapter.language, depth));
  }
  if (page.id === 'forest') {
    $('page-content').append(createForestFigure(chapter.language, depth));
  }
  if (page.id === 'mitochondria') {
    $('page-content').append(createMitochondriaFigure(chapter.language, depth));
  }
  if (page.id === 'christmas' && depth !== 'formal') {
    $('page-content').append(createChristmasFigure(chapter.language, depth));
  }
  if (page.id === 'language') {
    $('page-content').append(createLanguageFigure(chapter.language, depth));
  }
  if (page.id === 'surname' && depth !== 'formal') {
    $('page-content').append(createSurnameFigure(chapter.language, depth));
  }
  const sectionPaper = physicsPaperExcerpts[page.id];
  if (Object.hasOwn(physicsOutlines, page.id) && depth === 'overview') {
    $('page-content').replaceChildren(createPhysicsOutline(page.id, language));
    $('page-content').lang = 'en';
    $('page-content').dir = 'ltr';
    if (sectionPaper) {
      const heading = 'Additional material from Paper ' + sectionPaper.number;
      $('page-content').append(createPhysicsPaperExcerpt(sectionPaper, sectionPaper.overview, heading));
    }
  }
  if (depth === 'application') {
    const paper = sectionPaper ?? Object.values(physicsPaperExcerpts).find(entry =>
      page.id.startsWith(entry.prefix) && Object.hasOwn(entry.data, page.id.slice(entry.prefix.length)));
    if (paper) {
      const paperSection = sectionPaper ? 'opening' : page.id.slice(paper.prefix.length);
      $('page-content').replaceChildren(createPhysicsApplication(paper, paperSection));
      $('page-content').lang = 'en';
      $('page-content').dir = 'ltr';
    }
  }
  if (landing) {
    document.title = ui.brand;
    activeIntro = createIntro(language);
    const begin = link(locale.landing.begin, route(language, 'water-tank'));
    begin.className = 'begin-reading';
    $('page-content').replaceChildren(activeIntro.node, begin);
    $('page-content').lang = language;
    $('page-content').dir = locale.dir;
  }
  if (glossary) {
    $('page-content').replaceChildren(createGlossaryPage(term, language));
  } else if (!landing && !indexing) {
    addGlossaryTriggers($('page-content'), language, $('page-title'));
  }
  if (indexing) return;
  addWikipediaReferences($('page-content'), $('page-title'), language, page.id);
  if (currentPage !== page.id) {
    const restored = restoreGlossaryOrigin(currentPage);
    if (!restored) window.scrollTo(0, 0);
    if (!restored && currentPage && !mobileOpen) {
      const target = landing ? document.querySelector('.begin-reading') : $('page-title');
      target.focus({preventScroll: true});
    }
  } else if (hadDepthFocus) {
    $('depths').querySelector('[aria-current]').focus({preventScroll: true});
  }
  currentPage = page.id;
}

window.addEventListener('hashchange', render);
syncContents();
render();

const masthead = document.querySelector('.masthead');
new ResizeObserver(() => {
  document.documentElement.style.setProperty('--header', masthead.offsetHeight + 'px');
}).observe(masthead);
