/* Small, deliberately limited Markdown subset. No HTML parsing or innerHTML.
 * Authored text becomes text nodes; links allow HTTPS without credentials or
 * local fragments only. Unsupported syntax remains readable literal text.
 */
(function (root) {
  'use strict';
  function safeLink(value) {
    if (typeof value !== 'string' || /[\s\x00-\x1f\x7f\\]/.test(value)) return null;
    if (/^#[a-zA-Z0-9_-]+$/.test(value)) return value;
    try {
      const url = new URL(value);
      return url.protocol === 'https:' && !url.username && !url.password ? url.href : null;
    } catch (_) { return null; }
  }
  function inline(text) {
    const result = [];
    // Single pass; no nested HTML, recursive inline parser, or remote images.
    const pattern = /(`+)([^`\n]+)\1|\*\*([^*\n]+)\*\*|\*([^*\n]+)\*|\[([^\]\n]+)\]\(([^\s)]+)\)|\[([^\]\n]+)\]\[([a-z0-9-]+)\]|\[([a-z0-9-]+)\]/g;
    let cursor = 0;
    for (const match of text.matchAll(pattern)) {
      if (match.index > cursor) result.push({kind: 'text', text: text.slice(cursor, match.index)});
      if (match[2] !== undefined) result.push({kind: 'code', text: match[2]});
      else if (match[3] !== undefined) result.push({kind: 'strong', text: match[3]});
      else if (match[4] !== undefined) result.push({kind: 'em', text: match[4]});
      else if (match[5] !== undefined) result.push({kind: 'link', text: match[5], href: match[6]});
      else if (match[9] !== undefined) result.push({kind: 'reference', text: '[' + match[9] + ']', id: match[9]});
      else result.push({kind: 'reference', text: match[7], id: match[8]});
      cursor = match.index + match[0].length;
    }
    if (cursor < text.length || !result.length) result.push({kind: 'text', text: text.slice(cursor)});
    return result;
  }
  function blocks(markdown) {
    const lines = String(markdown).replace(/\r\n?/g, '\n').split('\n');
    const out = [];
    let i = 0;
    const start = line => /^(?:\s*$|#{1,6}\s|\s*`{3,}|\s*~{3,}|\s*[-*+]\s|\s*\d+[.)]\s|>\s)/.test(line);
    while (i < lines.length) {
      const line = lines[i];
      if (!line.trim()) { i++; continue; }
      const fence = line.match(/^\s*(`{3,}|~{3,})([^\s]*)\s*$/);
      if (fence) {
        const content = []; i++;
        while (i < lines.length && !(new RegExp('^\\s*' + fence[1][0] + '{' + fence[1].length + ',}\\s*$')).test(lines[i])) content.push(lines[i++]);
        if (i < lines.length) i++;
        out.push({kind: 'code', text: content.join('\n'), language: fence[2]}); continue;
      }
      const heading = line.match(/^(#{1,6})\s+(.+?)\s*#*$/);
      if (heading) { out.push({kind: 'heading', level: heading[1].length, text: heading[2]}); i++; continue; }
      const list = line.match(/^\s*(?:([-*+])|(\d+)[.)])\s+(.+)$/);
      if (list) {
        const ordered = Boolean(list[2]), items = [];
        while (i < lines.length) {
          const item = lines[i].match(/^\s*(?:([-*+])|(\d+)[.)])\s+(.+)$/);
          if (!item || Boolean(item[2]) !== ordered) break;
          items.push(item[3]); i++;
        }
        out.push({kind: 'list', ordered, items}); continue;
      }
      if (/^>\s?/.test(line)) {
        const quote = [];
        while (i < lines.length && /^>\s?/.test(lines[i])) quote.push(lines[i++].replace(/^>\s?/, ''));
        out.push({kind: 'quote', text: quote.join('\n')}); continue;
      }
      // Simple pipe tables, useful for authored comparisons; cells stay inline text.
      if (line.includes('|') && i + 1 < lines.length && /^\s*\|?\s*:?-{3,}/.test(lines[i + 1])) {
        const cells = row => row.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(x => x.trim());
        const headers = cells(line), rows = []; i += 2;
        while (i < lines.length && lines[i].includes('|') && lines[i].trim()) rows.push(cells(lines[i++]));
        out.push({kind: 'table', headers, rows}); continue;
      }
      const paragraph = [line]; i++;
      while (i < lines.length && !start(lines[i])) paragraph.push(lines[i++]);
      out.push({kind: 'paragraph', text: paragraph.join('\n')});
    }
    return out;
  }
  function chunks(markdown) {
    const parsed = blocks(markdown);
    const headingCount = parsed.filter(block => block.kind === 'heading' && block.level <= 2).length;
    const groups = [];
    for (const block of parsed) {
      if (!groups.length || (headingCount > 1 && block.kind === 'heading' && block.level <= 2)) groups.push([]);
      groups[groups.length - 1].push(block);
    }
    // Preserve whole blocks/fences; never truncate content to fit a disclosure.
    let sections;
    if (groups.length > 1) sections = groups;
    else {
      sections = [];
      const size = Math.max(1, Math.ceil(parsed.length / 3));
      for (let i = 0; i < parsed.length; i += size) sections.push(parsed.slice(i, i + size));
    }
    while (sections.length > 3) sections[2].push(...sections.splice(3, 1)[0]);
    return sections.map((content, i) => ({title: content.find(block => block.kind === 'heading')?.text || ['Mechanism and mental model', 'Choices and worked reasoning', 'Failure cases and transfer'][i], blocks: content}));
  }
  function appendInline(parent, text, sources = []) {
    for (const token of inline(text)) {
      if (token.kind === 'text') { parent.append(document.createTextNode(token.text)); continue; }
      let el;
      if (token.kind === 'link' || token.kind === 'reference') {
        const href = safeLink(token.kind === 'link' ? token.href : sources.find(source => source.id === token.id)?.url);
        if (!href) { parent.append(document.createTextNode(token.text)); continue; }
        el = document.createElement('a'); el.href = href; el.rel = 'noreferrer noopener';
      } else el = document.createElement(token.kind);
      el.textContent = token.text; parent.append(el);
    }
  }
  function renderBlocks(parent, parsed, sources = []) {
    for (const block of parsed) {
      let el;
      if (block.kind === 'heading') el = document.createElement('h' + Math.min(6, block.level + 2));
      else if (block.kind === 'code') {
        el = document.createElement('pre'); const code = document.createElement('code'); code.textContent = block.text;
        if (/^[a-zA-Z0-9_-]{1,30}$/.test(block.language)) code.dataset.language = block.language;
        el.append(code); parent.append(el); continue;
      } else if (block.kind === 'list') {
        el = document.createElement(block.ordered ? 'ol' : 'ul');
        for (const item of block.items) { const li = document.createElement('li'); appendInline(li, item, sources); el.append(li); }
        parent.append(el); continue;
      } else if (block.kind === 'table') {
        el = document.createElement('div'); el.className = 'table-wrap';
        const table = document.createElement('table'); el.append(table);
        const header = document.createElement('tr'); table.append(header);
        block.headers.forEach(text => { const th = document.createElement('th'); th.scope = 'col'; appendInline(th, text, sources); header.append(th); });
        block.rows.forEach(row => { const tr = document.createElement('tr'); table.append(tr); row.forEach(text => { const td = document.createElement('td'); appendInline(td, text, sources); tr.append(td); }); });
        parent.append(el); continue;
      } else el = document.createElement(block.kind === 'quote' ? 'blockquote' : 'p');
      appendInline(el, block.text, sources); parent.append(el);
    }
    return parent;
  }
  function render(parent, markdown, sources) { return renderBlocks(parent, blocks(markdown), sources); }
  const api = {safeLink, inline, blocks, chunks, appendInline, renderBlocks, render};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.CourseMarkdown = api;
})(typeof globalThis === 'undefined' ? this : globalThis);
