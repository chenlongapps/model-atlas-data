import { localLogo } from './data.mjs';

export function logoGroups(index) {
  const links = new Map(Object.keys(index.logos).map(id => [id, []]));
  const groups = Object.entries(index.missing).map(([kind, missing]) => {
    let covered = 0;
    for (const [key, id] of Object.entries(index[kind])) {
      if (!links.has(id)) continue;
      links.get(id).push({ kind, key });
      covered++;
    }
    return { kind, missing, covered, total: covered + missing.length };
  });
  return { groups, links };
}

export function showLogos(main, index, language, el, T) {
  if (!index?.missing || !index.catalog) {
    main.replaceChildren(el('p', { class: 'state' }, T.dataUnavailable));
    return;
  }
  const zh = language === 'zh-CN';
  const labels = zh
    ? { labs: '研发机构', families: '独立家族标识', providers: '服务商', organizations: '评测机构', benchmarks: '评测（含归档）', models: '模型展示' }
    : { labs: 'Labs', families: 'Family marks', providers: 'Providers', organizations: 'Organizations', benchmarks: 'Benchmarks incl. archive', models: 'Model display' };
  const { groups, links } = logoGroups(index);
  const grid = el('div', { class: 'logo-grid' });
  const count = el('span', { class: 'count', role: 'status' });
  const search = zh ? '搜索名称、资源或关联 ID' : 'Search name, asset or linked ID';
  const query = el('input', { type: 'search', placeholder: search, 'aria-label': search, oninput: update });
  function select(label, values) {
    return el('select', { 'aria-label': label, onchange: update },
      el('option', { value: '' }, label), Object.entries(values).map(([value, name]) => el('option', { value }, name)));
  }
  const category = select(zh ? '全部类型' : 'All types', labels);
  const format = select(zh ? '全部格式' : 'All formats', { svg: 'SVG', png: 'PNG' });
  const conversion = select(zh ? '全部处理方式' : 'All conversions', zh
    ? { original: '原始资源', extracted: '提取', traced: '自动描摹', 'ai-assisted': 'AI 辅助', manual: '人工重建' }
    : { original: 'Original', extracted: 'Extracted', traced: 'Traced', 'ai-assisted': 'AI assisted', manual: 'Manual' });
  const raw = el('input', { type: 'checkbox', onchange: update });
  const missing = el('input', { type: 'checkbox', onchange: update });
  const dialog = el('dialog', { class: 'logo-dialog', 'aria-labelledby': 'logo-title' });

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
      const stem = key === 'default' ? id : id + '-' + key;
      if (path !== 'logos/' + stem + '.svg' && path !== 'logos/' + stem + '.png') return null;
      const info = key === 'default' ? asset : asset.variant_info[key];
      return el('p', {}, el('a', { href: './' + path, target: '_blank', rel: 'noopener' }, path),
        ' · ', el('a', { href: './' + path, download: '' }, zh ? '下载' : 'Download'),
        ' · ', info.size, ' B · ', external(zh ? '来源' : 'Source', asset.variant_sources?.[key] || asset.source),
        el('small', { class: 'mono' }, 'SHA-256 ' + info.sha256));
    });
    dialog.replaceChildren(el('div', { class: 'dialog-heading' },
      el('h2', { id: 'logo-title' }, asset.name), el('button', { onclick: () => dialog.close(), 'aria-label': zh ? '关闭' : 'Close' }, '×')),
      el('div', { class: 'logo-pair' }, preview(id, 'light', 128), preview(id, 'dark', 128)),
      el('section', {}, external(zh ? '官网' : 'Website', asset.website), ' · ', asset.conversion, ' · ', asset.rights, asset.verified_at && ' · ' + asset.verified_at,
        el('p', {}, external(asset.license, asset.license_url)), asset.notes, downloads,
        groups.map(({ kind }) => {
          const ids = links.get(id).filter(link => link.kind === kind).map(({ key }) => {
            const host = kind === 'benchmarks' && index.benchmark_hosts[key];
            return host ? key + ' (' + host + ')' : key;
          });
          return ids.length ? el('p', {}, el('b', {}, labels[kind]), ' · ', ids.join(', ')) : null;
        })));
    dialog.showModal();
  }
  function update() {
    const term = query.value.trim().toLowerCase();
    const match = (...parts) => parts.some(part => part?.toLowerCase().includes(term));
    const type = category.value;
    raw.disabled = format.disabled = conversion.disabled = missing.checked;
    const cards = [];
    if (missing.checked) {
      for (const { kind, missing: keys } of groups) {
        if (type && kind !== type) continue;
        for (const key of keys) {
          const entry = index.catalog[kind]?.[key];
          if (match(key, entry?.name)) cards.push(el('article', { class: 'logo-card' },
            el('small', {}, labels[kind]), el('b', {}, key), entry && external(entry.name, entry.website), entry?.reason));
        }
      }
    } else {
      for (const [id, refs] of links) {
        const asset = index.logos[id];
        if (type && !refs.some(ref => ref.kind === type)) continue;
        if (format.value && asset.format !== format.value) continue;
        if (conversion.value && asset.conversion !== conversion.value) continue;
        if (!match(id, asset.name, ...refs.map(ref => ref.key))) continue;
        cards.push(el('button', { class: 'logo-card', onclick: () => details(id, asset) },
          el('span', { class: 'logo-pair' }, preview(id, 'light', 48), preview(id, 'dark', 48)),
          el('b', {}, asset.name), el('small', { class: 'mono' }, id),
          el('small', { class: asset.rights }, asset.format.toUpperCase(), ' · ', asset.rights)));
      }
    }
    count.textContent = String(cards.length);
    grid.replaceChildren(...(cards.length ? cards : [el('p', { class: 'state' }, T.empty)]));
  }
  main.replaceChildren(el('div', { class: 'page-heading' }, el('h1', {}, 'Logos'), count),
    el('div', { class: 'logo-coverage' }, groups.map(({ kind, covered, total }) =>
      el('button', { onclick: () => { category.value = kind; update(); } },
        labels[kind], el('b', {}, covered, ' / ', total, ' · ', total ? (100 * covered / total).toFixed(1) + '%' : '—')))),
    el('div', { class: 'toolbar logo-tools' }, el('label', { class: 'search-wrap' }, query),
      category, format, conversion, el('label', {}, missing, zh ? ' 只看缺失' : ' Missing only'),
      el('label', {}, raw, zh ? ' 隐藏对比底板' : ' Hide contrast plates')),
    grid, dialog);
  update();
}
