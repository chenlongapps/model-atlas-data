import { showLogos } from './logos.mjs';
import { modelLab, routeFor, parseRoute, filterModels, filterBenchmarks, sortEntries, sortBenchmarkResults, description, loadData } from './data.mjs';
import { messages, resolveLanguage, descriptionLocale } from './i18n.mjs';
import { createModelLogo } from './logo.mjs';
import { createSelect } from './select.mjs';
import { renderModalities } from './modalities.mjs';
import { createBenchmarkChart } from './chart.mjs';
import { hasBenchmarkCost } from './chart-data.mjs';

let savedLanguage;
try { savedLanguage = localStorage.getItem('model-atlas-language'); } catch { /* Optional preference. */ }
let language = resolveLanguage(savedLanguage, navigator.languages || [navigator.language]);
let T = messages[language];

const main = document.querySelector('#main');
const footer = document.querySelector('#data-info');
const pageScroll = document.querySelector('.page-scroll');
const backToTop = document.querySelector('#back-to-top');
function updateBackToTop() {
  backToTop.hidden = !(pageScroll.scrollTop > 400);
}
pageScroll.addEventListener('scroll', updateBackToTop, { passive: true });
backToTop.addEventListener('click', () => {
  const reduceMotion = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  pageScroll.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
  main.focus({ preventScroll: true });
});
updateBackToTop();
let data;
let loadError;
const state = { models: { query: '', lab: '', weights: '', sort: 'newest', page: 1, sortField: '', direction: 'asc' }, benchmarks: { query: '', category: '', page: 1, sortField: '', direction: 'asc', all: false } };
const pageSize = 50;
const chartStates = new Map();
let listingObserver, activeListing;
function disconnectListingObserver() {
  activeListing = undefined;
  if (!listingObserver) return;
  listingObserver.disconnect();
  listingObserver = undefined;
}

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(attrs)) {
    if (name === 'class') node.className = value;
    else if (name.startsWith('on')) node.addEventListener(name.slice(2), value);
    else if (value !== undefined && value !== null) node.setAttribute(name, String(value));
  }
  for (const child of children.flat(Infinity)) {
    if (child === null || child === undefined) continue;
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
}
function text(value) {
  if (value === undefined || value === null || value === '') return '—';
  if (typeof value === 'boolean') return value ? T.yes : T.no;
  if (typeof value === 'object') return JSON.stringify(value);
  return String(value);
}
function external(url, label) {
  try {
    const parsed = new URL(url);
    if (!['http:', 'https:'].includes(parsed.protocol)) return null;
    return el('a', { href: parsed.href, target: '_blank', rel: 'noopener noreferrer' }, label, ' ↗', el('span', { class: 'sr-only' }, T.external));
  } catch { return null; }
}
function compact(value) {
  if (typeof value !== 'number') return text(value);
  const result = new Intl.NumberFormat(language, { notation: 'compact', maximumFractionDigits: 1 }).format(value);
  return el('span', { title: value.toLocaleString(language), 'aria-label': value.toLocaleString(language) }, result);
}
function benchmarkCost(result) {
  const currency = result.cost_unit.split('/')[0].trim();
  const symbols = { USD: '$', CNY: '¥', JPY: '¥', EUR: '€', GBP: '£', KRW: '₩', INR: '₹' };
  const prefix = Object.hasOwn(symbols, currency) ? symbols[currency] : `${currency} `;
  const label = `${prefix}${result.cost.toFixed(2)}`;
  const original = `${result.cost} ${result.cost_unit}`;
  return el('span', { title: original, 'aria-label': original }, external(result.cost_source ?? result.source, label) || label);
}
function internal(kind, id, name, className = '') {
  return el('a', { href: routeFor(kind, id), class: className }, name);
}
function badge(value) {
  return el('span', { class: `pill${value === true ? ' open' : ''}` }, value === true ? T.open : value === false ? T.closed : T.unknown);
}
function labLabel(id) {
  const lab = modelLab(id);
  return el('span', { class: 'lab-label' }, createModelLogo(data?.logos, id, {
    missingLabel: T.logoUnavailable
  }), lab);
}
function heading(title, intro, count) {
  return el('div', { class: 'page-heading' }, el('h1', {}, title), el('span', { class: 'count' }, count), el('p', { class: 'sr-only' }, intro));
}
function section(title, content, subtitle = '') {
  return el('section', { class: 'detail-section' }, el('div', { class: 'section-heading' }, el('h2', {}, title), subtitle && el('p', {}, subtitle)), content);
}
function facts(entries) {
  return el('dl', { class: 'facts' }, entries.map(([label, value]) => el('div', { class: 'fact' }, el('dt', {}, label), el('dd', {}, value instanceof Node ? value : text(value)))));
}
function table(headers, rows, className = '', sorting = null) {
  if (!rows.length) return el('p', { class: 'state' }, T.empty);
  return el('div', { class: 'table-wrap', tabindex: '0', role: 'region', 'aria-label': headers.join(', ') }, el('table', { class: className },
    el('thead', {}, el('tr', {}, headers.map((h, i) => {
      const field = sorting?.fields[i];
      const active = field && sorting.state.sortField === field;
      return el('th', { scope: 'col', ...(active ? { 'aria-sort': sorting.state.direction === 'asc' ? 'ascending' : 'descending' } : {}) }, field
        ? el('button', { class: 'sort-button', 'data-sort': field, type: 'button', onclick: () => sorting.change(field) }, h, el('span', { 'aria-hidden': 'true' }, active ? (sorting.state.direction === 'asc' ? ' ↑' : ' ↓') : ' ↕')) : h);
    }))),
    el('tbody', {}, rows.map(row => el('tr', {}, row.map(cell => el('td', {}, cell instanceof Node ? cell : text(cell))))))));
}
function search(placeholder, current, change) {
  const input = el('input', { type: 'search', placeholder, 'aria-label': placeholder, oninput: event => change(event.target.value) });
  input.value = current;
  return el('div', { class: 'search-wrap' }, el('span', { class: 'search-icon', 'aria-hidden': 'true' }, '⌕'), input,
    el('button', { type: 'button', 'aria-label': T.clear, onclick: () => { input.value = ''; change(''); input.focus(); } }, '×'));
}
function listing(kind) {
  const isModel = kind === 'models', s = state[kind];
  const featured = !isModel && !!data.selectedBenchmarks;
  const showingAll = () => !featured || s.all;
  const collection = () => (isModel ? data.models : showingAll() ? data.benchmarks : data.selectedBenchmarks);
  const output = el('div');
  const countNode = el('span', { class: 'count' });
  const sentinel = el('div', { class: 'load-more', role: 'status', 'aria-live': 'polite' });
  const token = {};
  activeListing = token;
  let allToggle, totalCount = 0;
  const update = () => {
    if (activeListing !== token) return;
    const items0 = collection();
    if (allToggle) {
      allToggle.textContent = showingAll() ? T.showFeaturedBenchmarks : T.showAllBenchmarks;
      allToggle.setAttribute('aria-pressed', String(showingAll()));
    }
    countNode.textContent = (isModel ? T.countModels : T.countBenchmarks)(Object.keys(items0).length.toLocaleString(language));
    let items = isModel ? filterModels(items0, s)
      : filterBenchmarks(items0, { ...s, preserveOrder: !showingAll() });
    const values = isModel ? {
      name: ([id, item]) => item.name || id, lab: ([id]) => modelLab(id), release: ([, item]) => item.release_date,
      weights: ([, item]) => typeof item.open_weights === 'boolean' ? (item.open_weights ? 'open' : 'closed') : undefined,
      context: ([, item]) => item.limit?.context, results: ([id]) => (data.index.byModel.get(id) || []).length,
    } : { name: ([id, item]) => item.name || id, version: ([, item]) => item.version, category: ([, item]) => item.category, metric: ([, item]) => item.metric, unit: ([, item]) => item.unit, models: ([id]) => data.index.modelCountByBenchmark.get(id) };
    if (s.sortField && values[s.sortField]) items = sortEntries(items, values[s.sortField], s.direction);
    totalCount = items.length;
    const shown = Math.min(items.length, s.page * pageSize);
    const rows = items.slice(0, shown).map(([id, item]) => isModel ? [
      el('div', {}, internal('models', id, item.name || id, 'primary'), el('span', { class: 'sub mono' }, id)),
      labLabel(id), item.release_date, badge(item.open_weights), renderModalities(item.modalities?.input, T.modalityLabels), renderModalities(item.modalities?.output, T.modalityLabels), compact(item.limit?.context), (data.index.byModel.get(id) || []).length,
    ] : [
      el('div', {}, internal('benchmarks', id, item.name || id, 'primary'), el('span', { class: 'sub mono' }, id)),
      item.version, item.category, item.metric, item.unit, data.index.modelCountByBenchmark.get(id).toLocaleString(language),
      el('div', { class: 'description-cell' }, text(description(descriptionLocale(language, data.locale), 'benchmark', id, item.description))),
    ]);
    const sorting = { state: s, fields: isModel ? ['name', 'lab', 'release', 'weights', null, null, 'context', 'results'] : ['name', 'version', 'category', 'metric', 'unit', 'models', null], change: field => {
      s.direction = s.sortField === field && s.direction === 'asc' ? 'desc' : 'asc'; s.sortField = field; s.page = 1; update();
      output.querySelector(`[data-sort="${field}"]`)?.focus({ preventScroll: true });
    } };
    output.replaceChildren(table(isModel ? [T.model, T.organization, T.release, T.weights, T.input, T.output, T.context, T.results] : [T.benchmark, T.version, T.category, T.metric, T.unit, T.includedModels, T.description], rows, '', sorting), sentinel);
    const more = shown < items.length;
    sentinel.hidden = !items.length || (!more && shown <= pageSize);
    sentinel.textContent = items.length ? (more ? T.scrollForMore(items.length.toLocaleString(language)) : T.allResultsShown(items.length.toLocaleString(language))) : '';
    if (more && typeof IntersectionObserver === 'function') {
      if (!listingObserver) {
        listingObserver = new IntersectionObserver(entries => {
          if (entries.some(entry => entry.isIntersecting)) revealMore();
        }, { root: document.querySelector('.page-scroll'), rootMargin: '600px 0px' });
      }
      // Re-observing re-checks the sentinel when the list is still shorter than the viewport.
      listingObserver.unobserve(sentinel);
      listingObserver.observe(sentinel);
    } else listingObserver?.unobserve(sentinel);
  };
  function revealMore() {
    if (activeListing !== token || s.page * pageSize >= totalCount) return;
    s.page++;
    update();
  }
  const change = field => value => { s[field] = value; if (field === 'sort') s.sortField = ''; s.page = 1; update(); };
  const definitions = isModel ? data.models : data.benchmarks;
  const choices = isModel ? [...new Set(Object.keys(definitions).map(modelLab))].sort() : [...new Set(Object.values(definitions).flatMap(d => [d.category, ...(d.capabilities || [])]).filter(Boolean))].sort();
  const controls = [search(isModel ? T.searchModels : T.searchBenchmarks, s.query, change('query'))];
  if (isModel) controls.push(createSelect(T.organization, [['', T.allLabs], ...choices.map(v => [v, v])], s.lab, change('lab')),
    createSelect(T.weights, [['', T.allWeights], ['open', T.open], ['closed', T.closed], ['unknown', T.unknown]], s.weights, change('weights')),
    createSelect(T.release, [['newest', T.newest], ['oldest', T.oldest]], s.sort, change('sort')));
  else {
    controls.push(createSelect(T.category, [['', T.allCategories], ...choices.map(v => [v, v])], s.category, change('category')));
    if (featured) {
      allToggle = el('button', { type: 'button', class: 'toolbar-button', 'aria-pressed': String(showingAll()), onclick: () => { s.all = !s.all; s.page = 1; update(); } });
      controls.push(allToggle);
    }
  }
  main.replaceChildren(heading(isModel ? T.models : T.benchmarks, isModel ? T.modelIntro : T.benchmarkIntro, countNode), el('div', { class: 'toolbar' }, controls), output);
  update();
}
function resultTable(entries, forModel) {
  if (!entries.length) return el('p', { class: 'state' }, T.noResults);
  const showCost = !forModel && entries.some(entry => hasBenchmarkCost(entry.result));
  const rows = entries.map(entry => {
    const r = entry.result;
    const name = forModel ? (entry.status === 'matched' ? internal('benchmarks', entry.benchmarkId, r.name, 'primary') : el('span', {}, r.name, entry.status === 'ambiguous' ? [' ', el('span', { class: 'pill' }, T.ambiguous)] : [])) : internal('models', entry.modelId, data.models[entry.modelId]?.name || entry.modelId, 'primary');
    // Keep every present/future result field, including nested test conditions.
    const extra = Object.entries(r).filter(([key]) => !['name', 'score', 'effort', 'metric', 'version', 'source', ...(showCost ? ['cost', 'cost_unit', 'cost_source'] : [])].includes(key));
    const conditions = el('div', { class: 'conditions' }, extra.length ? extra.map(([key, value]) => el('span', { class: 'condition' }, el('b', {}, `${key}: `), text(value))) : '—');
    const cost = showCost && hasBenchmarkCost(r) ? benchmarkCost(r) : '—';
    return [name, Number.isFinite(r.score) ? r.score.toFixed(1) : r.score, ...(showCost ? [cost] : []), r.effort, r.metric, r.version, conditions, external(r.source, T.source) || text(r.source)];
  });
  return table([forModel ? T.benchmark : T.model, T.score, ...(showCost ? [T.cost] : []), T.effort, T.metric, T.version, T.conditions, T.source], rows, 'result-table');
}
function detailHeader(kind, id, title, desc) {
  const copy = el('button', { class: 'copy-button', type: 'button', 'aria-label': T.copyId, onclick: async () => {
    try { await navigator.clipboard.writeText(id); copy.textContent = T.copied; } catch { copy.textContent = T.copyUnavailable; }
  } }, T.copy);
  return el('div', { class: 'detail-header' }, el('div', { class: 'breadcrumbs' }, el('a', { href: routeFor(kind) }, kind === 'models' ? T.models : T.benchmarks), ' / ', kind === 'models' ? modelLab(id) : T.definition),
    el('h1', {}, title), desc && el('p', {}, desc), el('div', { class: 'code-line' }, el('code', {}, id), copy));
}
function modelParameters(parameters) {
  const count = value => Number.isFinite(value) && value > 0 ? `${value} B` : '—';
  const components = parameters?.components || [];
  const hasCount = entry => Number.isFinite(entry?.total_billion) && entry.total_billion > 0 || Number.isFinite(entry?.active_billion) && entry.active_billion > 0;
  if (!hasCount(parameters) && !components.some(hasCount)) return el('p', {}, T.noParameters);
  const provenance = entry => {
    const links = (entry.sources || []).map((url, index) => external(url, `${T.source} ${index + 1}`)).filter(Boolean);
    return el('div', { class: 'parameter-provenance' },
      links.length ? el('div', { class: 'external-links' }, links) : null,
      entry.notes ? el('p', { class: 'note' }, `${T.parameterNotes}: `, entry.notes) : null);
  };
  const totals = facts([[T.totalParameters, count(parameters.total_billion)], [T.activeParameters, count(parameters.active_billion)]]);
  totals.className = 'facts parameter-facts';
  return el('div', {}, totals, el('p', { class: 'note' }, T.parameterUnit), provenance(parameters),
    components.length ? el('div', { class: 'parameter-components' },
      el('h3', {}, T.componentParameters),
      table([T.component, T.totalParameters, T.activeParameters], components.map(component => [
        el('div', {}, el('strong', {}, component.name), provenance(component)), count(component.total_billion), count(component.active_billion),
      ]), 'parameter-table')) : null);
}
function modelDetail(id) {
  if (!Object.hasOwn(data.models, id)) return notFound();
  const m = data.models[id];
  const links = [...(m.links || []), ...(m.weights || [])].map(link => external(link.url, link.label || link.type || link.url)).filter(Boolean);
  const caps = Object.entries(m.capabilities || {}).map(([key, value]) => [key,
    value && typeof value === 'object' && Object.keys(value).length === 1 && 'supported' in value ? text(value.supported) : text(value)]);
  const modalities = Object.entries(m.modalities || {}).map(([key, value]) => [T.modalities(key), Array.isArray(value) ? value.join(', ') : text(value)]);
  const limitNames = { context: T.contextWindow, input: T.maxInput, output: T.maxOutput, request_bytes: T.requestBytes };
  const limits = Object.entries(m.limit || {}).map(([key, value]) => [limitNames[key] || key, compact(value)]);
  const entries = [...(data.index.byModel.get(id) || [])].sort((a, b) => a.result.name.localeCompare(b.result.name, undefined, { numeric: true, sensitivity: 'base' }));
  main.replaceChildren(detailHeader('models', id, m.name, description(descriptionLocale(language, data.locale), 'model', id, m.description)),
    section(T.overview, facts([[T.modelId, id], [T.organization, labLabel(id)], [T.family, m.family], [T.release, m.release_date], [T.weights, badge(m.open_weights)], [T.license, m.license]])),
    section(T.modelParameters, modelParameters(m.metadata?.modelatlas?.parameters)),
    section(T.sourcesLinks, links.length ? el('div', { class: 'external-links' }, links) : el('p', {}, T.noLinks)),
    section(T.capabilities, facts([...modalities, ...caps].length ? [...modalities, ...caps] : [[T.information, '—']])),
    section(T.limits, facts(limits.length ? limits : [[T.information, '—']])),
    section(T.results, el('div', {}, el('p', { class: 'note' }, T.matchNote, ' ', T.resultNote), resultTable(entries, true)), T.countRecords(entries.length.toLocaleString(language))));
}
function benchmarkDetail(id) {
  if (!Object.hasOwn(data.benchmarks, id)) return notFound();
  const b = data.benchmarks[id];
  const translated = descriptionLocale(language, data.locale)?.benchmark;
  const intro = ['description', 'detail', 'scoring']
    .map(field => translated?.[field]?.[id] || b[field]).filter(Boolean).join(' ');
  const links = [external(b.url, T.website), external(b.methodology, T.methodLink),
    ...(b.sources || []).map((source, i) => external(source, T.source + ' ' + (i + 1)))].filter(Boolean);
  const entries = sortBenchmarkResults(data.index.byBenchmark.get(id) || [], b);
  if (!chartStates.has(id)) chartStates.set(id, {});
  main.replaceChildren(detailHeader('benchmarks', id, b.name, intro),
    section(T.overview, facts([[T.benchmarkId, id], [T.version, b.version], [T.category, b.category], [T.organization, b.organization]])),
    section(T.definition, facts([[T.metric, b.metric], [T.unit, b.unit], [T.higherBetter, b.higher_is_better], [T.minScore, b.min_score], [T.maxScore, b.max_score]])),
    section(T.methodology, links.length ? el('div', { class: 'external-links' }, links) : el('p', {}, T.noLinks)),
    createBenchmarkChart({ id, definition: b, entries, models: data.models, manifest: data.manifest, logos: data.logos, language, T, state: chartStates.get(id) }),
    section(T.modelResults, el('div', {}, el('p', { class: 'note' }, T.matchNote, ' ', typeof b.higher_is_better === 'boolean' ? T.sortedResultNote : T.resultNote), resultTable(entries, false)), T.countRecords(entries.length.toLocaleString(language))));
}
function notFound() {
  main.replaceChildren(el('p', { class: 'eyebrow' }, T.dataExplorer), el('h1', {}, T.notFound), el('p', {}, T.notFoundText), el('a', { href: routeFor('models') }, T.backModels));
}
function updateLogoHash(category, familyStatus) {
  const params = new URLSearchParams();
  if (category) params.set('category', category);
  if (familyStatus) params.set('family_status', familyStatus);
  const query = params.toString();
  const hash = query ? '#/logos?' + query : '#/logos';
  if (location.hash !== hash) history.replaceState(null, '', hash);
}
function render(scroll = true) {
  if (!data) return;
  disconnectListingObserver();
  const route = parseRoute(location.hash);
  document.querySelectorAll('[data-nav]').forEach(link => {
    const active = link.dataset.nav === route.kind;
    link.classList.toggle('active', active);
    if (active) link.setAttribute('aria-current', 'page'); else link.removeAttribute('aria-current');
  });
  if (route.kind === 'notfound') notFound();
  else if (route.kind === 'logos') showLogos(main, data.logos, language, el, T, {
    category: route.category || '',
    familyStatus: route.familyStatus || '',
    onCategory: category => updateLogoHash(category, parseRoute(location.hash).familyStatus || ''),
    onFamilyStatus: familyStatus => updateLogoHash(parseRoute(location.hash).category || '', familyStatus),
  });
  else if (route.id === undefined) listing(route.kind);
  else if (route.kind === 'models') modelDetail(route.id);
  else benchmarkDetail(route.id);
  if (scroll === true) document.querySelector('.page-scroll').scrollTo(0, 0);
}
function showManifest(manifest) {
  if (!manifest) return footer.replaceChildren(el('span', {}, T.manifestMissing));
  footer.replaceChildren(...[[T.dataVersion, manifest.data_version], [T.published, manifest.published_at], [T.commit, manifest.git_commit]].map(([label, value]) => el('span', {}, `${label}: ${text(value)}`)));
}
async function start() {
  loadError = undefined;
  main.replaceChildren(el('p', { class: 'state', role: 'status' }, T.loading));
  try {
    data = await loadData();
    showManifest(data.manifest);
    render();
  } catch (error) {
    loadError = error;
    showError();
    showManifest(null);
  }
}
function showError() {
  main.replaceChildren(el('div', { class: 'state', role: 'alert' }, el('p', {}, T.error), el('p', { class: 'mono' }, loadError.message), el('button', { type: 'button', onclick: start }, T.retry)));
}
const themeButton = document.querySelector('#theme');
let theme = 'system';
try { theme = localStorage.getItem('model-atlas-theme') || 'system'; } catch { /* Storage can be disabled. */ }
if (!['system', 'light', 'dark'].includes(theme)) theme = 'system';
function applyTheme() {
  if (theme === 'system') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = theme;
  const name = T[{ system: 'themeSystem', light: 'themeLight', dark: 'themeDark' }[theme]];
  themeButton.textContent = `${T.themeLabel}: ${name}`;
  themeButton.setAttribute('aria-label', `${T.changeTheme}: ${name}`);
}
themeButton.addEventListener('click', () => {
  theme = ({ system: 'light', light: 'dark', dark: 'system' })[theme];
  try { localStorage.setItem('model-atlas-theme', theme); } catch { /* Optional preference. */ }
  applyTheme();
});
applyTheme();
const searchDialog = document.querySelector('#search-dialog');
const searchInput = document.querySelector('#global-search');
const searchResults = document.querySelector('#search-results');
const searchCount = document.querySelector('#search-count');
const menu = document.querySelector('#mobile-menu');
function updateGlobalSearch() {
  const query = searchInput.value.trim().toLowerCase();
  if (!data) { searchCount.textContent = T.dataUnavailable; searchResults.replaceChildren(); return; }
  if (!query) { searchCount.textContent = T.searchHint; searchResults.replaceChildren(); return; }
  const models = filterModels(data.models, { query }).map(([id, item]) => ({ kind: 'models', id, name: item.name || id }));
  const benchmarks = filterBenchmarks(data.benchmarks, { query }).map(([id, item]) => ({ kind: 'benchmarks', id, name: item.name || id }));
  const results = [...models, ...benchmarks];
  searchCount.textContent = `${T.countResults(results.length.toLocaleString(language))}${results.length > 50 ? ` · ${T.first50}` : ''}`;
  searchResults.replaceChildren(...results.slice(0, 50).map(item => el('a', { class: 'search-result', href: routeFor(item.kind, item.id), onclick: () => searchDialog.close() },
    el('span', { class: 'search-result-title' }, item.name), el('span', { class: 'search-kind' }, item.kind === 'models' ? T.model : T.benchmark), el('span', { class: 'mono search-id' }, item.id))));
}
function openSearch() {
  if (!searchDialog.open) searchDialog.showModal();
  updateGlobalSearch();
  searchInput.focus();
}
document.querySelector('#search-trigger').addEventListener('click', openSearch);
document.addEventListener('keydown', event => {
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') { event.preventDefault(); if (menu.open) menu.close(); openSearch(); }
});
searchInput.addEventListener('input', updateGlobalSearch);
document.querySelector('#menu-trigger').addEventListener('click', () => menu.showModal());
menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => menu.close()));
document.querySelectorAll('[data-close]').forEach(button => button.addEventListener('click', () => document.getElementById(button.dataset.close).close()));
document.querySelector('.skip').addEventListener('click', event => { event.preventDefault(); main.focus(); });
window.addEventListener('hashchange', () => render());
const languageSelect = document.querySelector('#language');
function applyLanguage() {
  T = messages[language];
  document.documentElement.lang = language;
  document.title = T.title;
  document.querySelector('meta[name="description"]').content = T.metaDescription;
  document.querySelectorAll('[data-i18n]').forEach(node => { node.textContent = T[node.dataset.i18n]; });
  document.querySelectorAll('[data-i18n-aria]').forEach(node => node.setAttribute('aria-label', T[node.dataset.i18nAria]));
  document.querySelectorAll('[data-i18n-placeholder]').forEach(node => node.setAttribute('placeholder', T[node.dataset.i18nPlaceholder]));
  languageSelect.replaceChildren(createSelect(T.language, [['en', 'English'], ['zh-CN', '中文']], language, value => {
    language = value;
    try { localStorage.setItem('model-atlas-language', language); } catch { /* Optional preference. */ }
    applyLanguage();
    languageSelect.querySelector('button').focus({ preventScroll: true });
  }));
  applyTheme();
  if (data) { render(false); showManifest(data.manifest); }
  else if (loadError) { showError(); showManifest(null); }
  else { main.replaceChildren(el('p', { class: 'state', role: 'status' }, T.loading)); footer.textContent = T.loadingRelease; }
  if (searchDialog.open) updateGlobalSearch();
}
applyLanguage();
start();
