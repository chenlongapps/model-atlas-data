import { localLogo } from './data.mjs';

export const LOGO_CATEGORIES = ['model', 'organization', 'benchmark'];
export const FAMILY_STATUSES = ['dedicated', 'brand_reuse', 'lab_fallback', 'missing'];
const CATEGORY_DIRECTORIES = { model: 'models', organization: 'organizations', benchmark: 'benchmarks' };
const FAMILY_LAYER_LABELS = { models: '[models]', families: '[families]', labs: '[labs]' };

export function logoCategoryCounts(index) {
  const counts = { all: 0, model: 0, organization: 0, benchmark: 0 };
  for (const asset of Object.values(index?.logos || {})) {
    if (!LOGO_CATEGORIES.includes(asset?.category)) continue;
    counts[asset.category] += 1;
    counts.all += 1;
  }
  return counts;
}

export function familyStatusCounts(index) {
  const s = index?.family_stats;
  if (!s) return { total: 0, dedicated: 0, brand_reuse: 0, lab_fallback: 0, available: 0, missing: 0 };
  return {
    total: s.total, dedicated: s.dedicated, brand_reuse: s.brand_reuse,
    lab_fallback: s.lab_fallback, available: s.available, missing: s.missing,
  };
}

// Per-family resolution entries for Explorer filtering and traceability. Reuses the
// resolved logo asset (and therefore its physical category and path) without copying it.
export function familyEntries(index, { status = '', query = '', category = '' } = {}) {
  if (!index?.family_details || !FAMILY_STATUSES.includes(status)) return [];
  const term = query.trim().toLowerCase();
  return Object.entries(index.family_details)
    .filter(([key, detail]) => {
      if (detail.status !== status) return false;
      const asset = detail.logo ? index.logos?.[detail.logo] : null;
      if (category && asset && asset.category !== category) return false;
      if (term && !(key + ' ' + (detail.logo || '') + ' ' + (asset?.name || '') + ' ' + detail.status + ' ' + detail.layer).toLowerCase().includes(term)) return false;
      return true;
    })
    .sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0);
}

export function logoGroups(index) {
  const links = new Map(Object.keys(index.logos).map(id => [id, []]));
  const groups = Object.entries(index.missing).map(([kind, missing]) => {
    let covered = 0;
    for (const [key, id] of Object.entries(index[kind] || {})) {
      if (!links.has(id)) continue;
      links.get(id).push({ kind, key });
      covered++;
    }
    return { kind, missing, covered, total: covered + missing.length };
  });
  return { groups, links };
}

export function showLogos(main, index, language, el, T, options = {}) {
  if (!index?.missing || !index.catalog) {
    main.replaceChildren(el('p', { class: 'state' }, T.dataUnavailable));
    return;
  }
  const zh = language === 'zh-CN';
  const labels = zh
    ? { labs: '研发机构', families: '模型家族（含复用与回退）', providers: '服务商', organizations: '评测机构', benchmarks: '评测（含归档）', models: '模型展示' }
    : { labs: 'Labs', families: 'Families (incl. reuse)', providers: 'Providers', organizations: 'Organizations', benchmarks: 'Benchmarks incl. archive', models: 'Model display' };
  const familyStatusLabels = zh
    ? { dedicated: '独立标识', brand_reuse: '品牌复用', lab_fallback: '机构回退', missing: '真正缺失' }
    : { dedicated: 'Dedicated', brand_reuse: 'Brand reuse', lab_fallback: 'Lab fallback', missing: 'Truly missing' };
  const familyMetricLabels = zh
    ? { total: '家族总数', dedicated: '独立家族 Logo', brand_reuse: '品牌 Logo 复用', lab_fallback: '机构 Logo 回退', available: '最终可用 Logo', missing: '真正缺失' }
    : { total: 'Families', dedicated: 'Dedicated family logo', brand_reuse: 'Brand logo reuse', lab_fallback: 'Lab logo fallback', available: 'Available logo', missing: 'Truly missing' };
  const categoryLabels = {
    model: T.logoModels,
    organization: T.logoOrganizations,
    benchmark: T.logoBenchmarks,
  };
  const counts = logoCategoryCounts(index);
  let activeCategory = LOGO_CATEGORIES.includes(options.category) ? options.category : '';
  let activeFamilyStatus = FAMILY_STATUSES.includes(options.familyStatus) ? options.familyStatus : '';
  const { groups, links } = logoGroups(index);
  const grid = el('div', { class: 'logo-grid' });
  const count = el('span', { class: 'count', role: 'status' });
  const search = zh ? '搜索名称、资源或关联 ID' : 'Search name, asset or linked ID';
  const query = el('input', { type: 'search', placeholder: search, 'aria-label': search, oninput: update });
  function select(label, values) {
    return el('select', { 'aria-label': label, onchange: update },
      el('option', { value: '' }, label), Object.entries(values).map(([value, name]) => el('option', { value }, name)));
  }
  const typeFilter = select(zh ? '全部类型' : 'All types', labels);
  const familyStatusFilter = select(zh ? '全部家族状态' : 'All family states', Object.fromEntries(
    FAMILY_STATUSES.map(s => [s, (zh ? '家族：' : 'Family: ') + familyStatusLabels[s]])));
  const format = select(zh ? '全部格式' : 'All formats', { svg: 'SVG', png: 'PNG' });
  const conversion = select(zh ? '全部处理方式' : 'All conversions', zh
    ? { original: '原始资源', extracted: '提取', traced: '自动描摹', 'ai-assisted': 'AI 辅助', manual: '人工重建' }
    : { original: 'Original', extracted: 'Extracted', traced: 'Traced', 'ai-assisted': 'AI assisted', manual: 'Manual' });
  const raw = el('input', { type: 'checkbox', onchange: update });
  const missing = el('input', { type: 'checkbox', onchange: update });
  const dialog = el('dialog', { class: 'logo-dialog', 'aria-labelledby': 'logo-title' });
  const categoryBar = el('div', { class: 'logo-categories', role: 'group', 'aria-label': T.logoCategoryFilter });
  const familySummaryBar = el('div', { class: 'logo-coverage logo-family-coverage', 'aria-label': zh ? '家族 Logo 覆盖率' : 'Family logo coverage' });
  const familySummaryItems = [];

  function categoryButton(value, label, total) {
    return el('button', {
      type: 'button', class: 'logo-category' + (value === activeCategory ? ' active' : ''),
      'aria-pressed': String(value === activeCategory),
      onclick: () => {
        activeCategory = value;
        options.onCategory?.(value);
        renderCategories();
        update();
      },
    }, el('span', {}, label), el('span', { class: 'logo-category-count' }, total.toLocaleString(language)));
  }
  function renderCategories() {
    categoryBar.replaceChildren(
      categoryButton('', T.logoAll, counts.all),
      ...LOGO_CATEGORIES.map(category => categoryButton(category, categoryLabels[category], counts[category])));
  }
  function renderFamilySummary() {
    const s = familyStatusCounts(index);
    const pct = n => s.total ? (100 * n / s.total).toFixed(2) + '%' : '—';
    familySummaryBar.replaceChildren();
    familySummaryItems.length = 0;
    for (const key of ['total', 'dedicated', 'brand_reuse', 'lab_fallback', 'available', 'missing']) {
      const status = FAMILY_STATUSES.includes(key) ? key : '';
      const valueText = status || key === 'available' ? s[key] + ' · ' + pct(s[key]) : s[key].toLocaleString(language);
      const children = [el('small', {}, familyMetricLabels[key]), el('b', {}, valueText)];
      if (status) {
        const node = el('button', {
          type: 'button', class: 'logo-family-metric',
          onclick: () => { familyStatusFilter.value = status; update(); },
        }, ...children);
        familySummaryBar.append(node);
        familySummaryItems.push({ status, node });
      } else {
        familySummaryBar.append(el('div', { class: 'logo-family-metric' }, ...children));
      }
    }
  }

  function validAssetPath(asset, id, key) {
    const directory = CATEGORY_DIRECTORIES[asset.category];
    const stem = key === 'default' ? id : id + '-' + key;
    const base = directory ? 'logos/' + directory + '/' + stem : 'logos/' + stem;
    return base + '.svg' === (key === 'default' ? asset.file : asset.variants?.[key]) ||
      base + '.png' === (key === 'default' ? asset.file : asset.variants?.[key]);
  }
  function preview(id, theme, size) {
    const asset = localLogo(index, id, theme);
    if (!asset) return null;
    return el('span', { class: 'logo-preview ' + theme, title: theme },
      el('img', { alt: '', loading: 'lazy', width: size, height: size, src: asset.url, style: raw.checked ? '' : 'background:' + asset.background }));
  }
  function external(label, href) {
    return /^https:\/\//.test(href) ? el('a', { href, target: '_blank', rel: 'noopener noreferrer' }, label, ' ↗') : null;
  }
  function details(id, asset) {
    const downloads = Object.entries({ default: asset.file, ...asset.variants }).map(([key, path]) => {
      if (!validAssetPath(asset, id, key)) return null;
      const info = key === 'default' ? asset : asset.variant_info[key];
      return el('p', {}, el('a', { href: './' + path, target: '_blank', rel: 'noopener' }, path),
        ' · ', el('a', { href: './' + path, download: '' }, zh ? '下载' : 'Download'),
        ' · ', info.size, ' B · ', external(zh ? '来源' : 'Source', asset.variant_sources?.[key] || asset.source),
        el('small', { class: 'mono' }, 'SHA-256 ' + info.sha256));
    });
    dialog.replaceChildren(el('div', { class: 'dialog-heading' },
      el('h2', { id: 'logo-title' }, asset.name), el('button', { onclick: () => dialog.close(), 'aria-label': zh ? '关闭' : 'Close' }, '×')),
      el('div', { class: 'logo-pair' }, preview(id, 'light', 128), preview(id, 'dark', 128)),
      el('section', {}, external(zh ? '官网' : 'Website', asset.website), ' · ', categoryLabels[asset.category], ' · ', asset.conversion, ' · ', asset.rights, asset.verified_at && ' · ' + asset.verified_at,
        el('p', {}, external(asset.license, asset.license_url)), asset.notes, downloads,
        groups.map(({ kind }) => {
          const ids = links.get(id).filter(link => link.kind === kind).map(({ key }) => {
            if (kind === 'benchmarks' && index.benchmark_hosts[key]) return key + ' (' + index.benchmark_hosts[key] + ')';
            if (kind === 'families' && index.family_details?.[key]) return key + ' [' + familyStatusLabels[index.family_details[key].status] + ']';
            return key;
          });
          return ids.length ? el('p', {}, el('b', {}, labels[kind]), ' · ', ids.join(', ')) : null;
        })));
    dialog.showModal();
  }
  function update() {
    const nextFamilyStatus = FAMILY_STATUSES.includes(familyStatusFilter.value) ? familyStatusFilter.value : '';
    const familyStatusChanged = nextFamilyStatus !== activeFamilyStatus;
    activeFamilyStatus = nextFamilyStatus;
    if (familyStatusChanged) options.onFamilyStatus?.(activeFamilyStatus);
    for (const item of familySummaryItems) {
      const on = item.status === activeFamilyStatus;
      item.node.className = 'logo-family-metric' + (on ? ' active' : '');
      item.node.setAttribute('aria-pressed', String(on));
    }
    const familyMode = Boolean(activeFamilyStatus);
    const term = query.value.trim().toLowerCase();
    const match = (...parts) => parts.some(part => part?.toLowerCase().includes(term));
    const type = typeFilter.value;
    typeFilter.disabled = familyMode;
    missing.disabled = familyMode;
    format.disabled = conversion.disabled = missing.checked || familyMode;
    raw.disabled = !familyMode && missing.checked;
    const cards = [];
    if (familyMode) {
      for (const [key, detail] of familyEntries(index, { status: activeFamilyStatus, query: term, category: activeCategory })) {
        const asset = detail.logo ? index.logos[detail.logo] : null;
        const layer = FAMILY_LAYER_LABELS[detail.layer] || detail.layer;
        const meta = [
          el('small', { class: 'logo-family-state status-' + detail.status }, familyStatusLabels[detail.status]),
          el('small', { class: 'mono' }, detail.logo || (zh ? '无可用 Logo' : 'No logo')),
          el('small', {}, (zh ? '层级 ' : 'Layer ') + layer + ' · ' + detail.model_count + (zh ? ' 个模型' : ' models') +
            (detail.mixed ? (zh ? ' · 部分模型另有覆盖' : ' · some models overridden') : '') +
            (asset ? (zh ? ' · 资源：' : ' · asset: ') + categoryLabels[asset.category] : '')),
        ];
        if (asset) {
          cards.push(el('button', { class: 'logo-card', onclick: () => details(detail.logo, asset) },
            el('span', { class: 'logo-pair' }, preview(detail.logo, 'light', 48), preview(detail.logo, 'dark', 48)),
            el('b', {}, key), ...meta));
        } else {
          cards.push(el('article', { class: 'logo-card' }, el('b', {}, key), ...meta));
        }
      }
    } else if (missing.checked) {
      for (const { kind, missing: keys } of groups) {
        if (type && kind !== type) continue;
        for (const key of keys) {
          const entry = index.catalog[kind]?.[key];
          const heading = kind === 'families' ? familyStatusLabels.missing + ' · ' + labels.families : labels[kind];
          cards.push(el('article', { class: 'logo-card' },
            el('small', {}, heading), el('b', {}, key), entry && external(entry.name, entry.website), entry?.reason));
        }
      }
    } else {
      for (const [id, refs] of links) {
        const asset = index.logos[id];
        if (activeCategory && asset.category !== activeCategory) continue;
        if (type && !refs.some(ref => ref.kind === type)) continue;
        if (format.value && asset.format !== format.value) continue;
        if (conversion.value && asset.conversion !== conversion.value) continue;
        if (!match(id, asset.name, categoryLabels[asset.category], ...refs.map(ref => ref.key))) continue;
        cards.push(el('button', { class: 'logo-card', onclick: () => details(id, asset) },
          el('span', { class: 'logo-pair' }, preview(id, 'light', 48), preview(id, 'dark', 48)),
          el('b', {}, asset.name), el('small', { class: 'mono' }, id),
          el('small', { class: 'logo-category-label' }, categoryLabels[asset.category], ' · ', asset.format.toUpperCase()),
          el('small', { class: asset.rights }, asset.rights)));
      }
    }
    count.textContent = String(cards.length);
    grid.replaceChildren(...(cards.length ? cards : [el('p', { class: 'state' }, T.empty)]));
  }
  renderCategories();
  renderFamilySummary();
  main.replaceChildren(el('div', { class: 'page-heading' }, el('h1', {}, 'Logos'), count),
    categoryBar,
    familySummaryBar,
    el('div', { class: 'logo-coverage' }, groups.map(({ kind, covered, total }) =>
      el('button', { onclick: () => { familyStatusFilter.value = ''; typeFilter.value = kind; update(); } },
        labels[kind], el('b', {}, covered, ' / ', total, ' · ', total ? (100 * covered / total).toFixed(1) + '%' : '—')))),
    el('div', { class: 'toolbar logo-tools' }, el('label', { class: 'search-wrap' }, query),
      typeFilter, familyStatusFilter, format, conversion, el('label', {}, missing, zh ? ' 只看缺失' : ' Missing only'),
      el('label', {}, raw, zh ? ' 隐藏对比底板' : ' Hide contrast plates')),
    grid, dialog);
  familyStatusFilter.value = activeFamilyStatus;
  update();
}
