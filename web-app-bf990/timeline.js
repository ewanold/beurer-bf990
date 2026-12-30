'use strict';
// Timeline page of the Android app. Grouping, axis and trend follow HistoryStore, ChartRange and Trend.

const TEXT = {
  en: {title: 'Diagnostic scale BF990', ranges: ['28 days', '6 months', 'All'], user: 'User', language: 'Language', backup: 'Download backup', last: 'Last upload: ',
    never: 'No upload yet', loading: 'Loading …', failed: 'Loading failed: ', empty: 'No readings', averaged: 'Older values are averaged.',
    metrics: ['Weight (kg)', 'BMI', 'Body fat (%)', 'Body water (%)', 'Muscle (%)']},
  de: {title: 'Diagnosewaage BF990', ranges: ['28 Tage', '6 Monate', 'Alle'], user: 'Benutzer', language: 'Sprache', backup: 'Sicherung herunterladen', last: 'Letzte Übertragung: ',
    never: 'Noch keine Übertragung', loading: 'Lädt …', failed: 'Laden fehlgeschlagen: ', empty: 'Keine Messwerte', averaged: 'Ältere Werte werden gemittelt.',
    metrics: ['Gewicht (kg)', 'BMI', 'Körperfett (%)', 'Körperwasser (%)', 'Muskeln (%)']},
};

const DAY = 86400000;
const dayNumber = date => Date.parse((date.length === 7 ? date + '-01' : date) + 'T00:00:00Z') / DAY;
const isoDate = number => new Date(number * DAY).toISOString().slice(0, 10);

function localToday() {
  const now = new Date();
  return Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / DAY;
}

/** Six calendar months earlier; the day is limited to the length of that month. */
function sixMonthsBefore(today) {
  const d = new Date(today * DAY), year = d.getUTCFullYear(), month = d.getUTCMonth() - 6;
  const lastDay = new Date(Date.UTC(year, month + 1, 0)).getUTCDate();
  return isoDate(Date.UTC(year, month, Math.min(d.getUTCDate(), lastDay)) / DAY);
}

/** rows: [day, weight, bmi, fat, water, muscle]; range: 0 = 28 days, 1 = 6 months, 2 = all. */
function points(rows, metric, range, today) {
  const dailyCut = isoDate(today - 27), weeklyCut = sixMonthsBefore(today);
  const result = [], weeks = new Map(), months = new Map();
  const add = (map, key, date, last, sum, n) => {
    const b = map.get(key) || {date, last, sum: 0, n: 0};
    b.sum += sum; b.n += n; if (last > b.last) b.last = last;
    map.set(key, b);
  };
  for (const row of rows) {
    const day = row[0], value = row[metric + 1], number = dayNumber(day);
    if (day >= dailyCut) { if (value !== null) result.push({date: day, value}); continue; }
    const monday = isoDate(number - (number + 3) % 7); // day 0 (1970-01-01) was a Thursday
    add(weeks, monday + '|' + day.slice(0, 7), monday, day, value === null ? 0 : value, value === null ? 0 : 1);
  }
  for (const [key, week] of weeks) {
    if (week.last < weeklyCut) { const month = key.slice(11); add(months, month, month, week.last, week.sum, week.n); }
    else if (range >= 1 && week.n) result.push({date: week.date, value: week.sum / week.n});
  }
  if (range === 2) for (const month of months.values()) if (month.n) result.push({date: month.date, value: month.sum / month.n});
  return result.sort((a, b) => a.date < b.date ? -1 : a.date > b.date ? 1 : 0);
}

/** Least-squares line, or null with fewer than two distinct days. */
function trend(xs, ys) {
  const n = xs.length, mx = xs.reduce((a, b) => a + b, 0) / n, my = ys.reduce((a, b) => a + b, 0) / n;
  let sxx = 0, sxy = 0;
  xs.forEach((x, i) => { sxx += (x - mx) ** 2; sxy += (x - mx) * (ys[i] - my); });
  if (!sxx) return null;
  return x => my + sxy / sxx * (x - mx);
}

/** Seven evenly spaced ticks around the values. */
function axis(min, max) {
  const span = max - min, padding = span > 1e-6 /* ignore rounding noise */ ? span * 0.2 : Math.max(Math.abs(min) * 0.02, 0.1);
  const low = min - padding, high = max + padding;
  let desired = (high - low) / 6;
  if (desired >= 1) desired = Math.ceil(desired);
  for (let magnitude = 10 ** Math.floor(Math.log10(desired)); ; magnitude *= 10) {
    for (const factor of [1, 2, 2.5, 5, 10]) {
      const step = Number((factor * magnitude).toPrecision(12));
      if (step + 1e-10 < desired || (desired >= 1 && !Number.isInteger(step))) continue;
      const base = Math.floor(low / step) * step;
      if (base + 6 * step + step * 1e-9 >= high) return {min: base, max: base + 6 * step, step, decimals: (String(step).split('.')[1] || '').length};
    }
  }
}

function startPage() {
  // The saved choice wins; otherwise the browser language decides.
  let lang = localStorage.getItem('bf990-language');
  if (!TEXT[lang]) lang = (navigator.language || 'en').startsWith('de') ? 'de' : 'en';
  let t = TEXT[lang];
  const $ = id => document.getElementById(id);
  const number = (v, decimals) => v.toLocaleString(lang, {minimumFractionDigits: decimals, maximumFractionDigits: decimals, useGrouping: false});
  let data = null, failure = '', range = 0, user = localStorage.getItem('bf990-user');

  function buttons(box, labels, selected, choose) {
    box.replaceChildren(...labels.map((label, i) => {
      const b = document.createElement('button');
      b.textContent = label; b.setAttribute('aria-pressed', i === selected); b.onclick = () => choose(i);
      return b;
    }));
  }

  function chart(card, title, list) {
    const heading = document.createElement('h2');
    heading.textContent = title; card.append(heading);
    const width = card.clientWidth - 16, height = 190, left = 52, right = width - 14, top = 12, bottom = height - 30;
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', `0 0 ${width} ${height}`); svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', title);
    card.append(svg);
    if (!list.length) { svg.innerHTML = `<text x="${left}" y="${top + 30}">${t.empty}</text>`; return; }
    const first = dayNumber(list[0].date), last = dayNumber(list[list.length - 1].date);
    const xs = list.map(p => dayNumber(p.date)), ys = list.map(p => p.value), fit = trend(xs, ys);
    const all = fit ? [...ys, fit(first), fit(last)] : ys, a = axis(Math.min(...all), Math.max(...all));
    const x = d => first === last ? (left + right) / 2 : left + (right - left) * (d - first) / (last - first);
    const y = v => bottom - (v - a.min) / (a.max - a.min) * (bottom - top);
    let out = '';
    for (let i = 0; i <= 6; i++) {
      const v = a.min + i * a.step;
      out += `<line class="grid" x1="${left}" x2="${right}" y1="${y(v)}" y2="${y(v)}"/><text x="${left - 8}" y="${y(v) + 4}" text-anchor="end">${number(v, a.decimals)}</text>`;
    }
    if (fit) out += `<line class="trend" x1="${left}" y1="${y(fit(first))}" x2="${right}" y2="${y(fit(last))}"/>`;
    out += `<line class="cursor" y1="${top}" y2="${bottom}"/><polyline class="line" points="${list.map((p, i) => x(xs[i]) + ',' + y(p.value)).join(' ')}"/>`;
    list.forEach((p, i) => { out += `<circle class="dot" cx="${x(xs[i])}" cy="${y(p.value)}" r="3"/>`; });
    out += `<text x="${left}" y="${bottom + 20}">${list[0].date}</text>`;
    if (first !== last) out += `<text x="${right}" y="${bottom + 20}" text-anchor="end">${list[list.length - 1].date}</text>`;
    svg.innerHTML = out;

    const tip = document.createElement('div'), cursor = svg.querySelector('.cursor');
    tip.className = 'tip'; tip.hidden = true; card.append(tip);
    const show = event => {
      const px = event.clientX - svg.getBoundingClientRect().left;
      let best = 0;
      xs.forEach((d, i) => { if (Math.abs(x(d) - px) < Math.abs(x(xs[best]) - px)) best = i; });
      const cx = x(xs[best]);
      cursor.setAttribute('x1', cx); cursor.setAttribute('x2', cx); cursor.style.visibility = 'visible';
      tip.textContent = list[best].date + ': ' + number(list[best].value, 1); tip.hidden = false;
      const half = tip.offsetWidth / 2;
      tip.style.left = Math.min(Math.max(cx + 8, half + 4), card.clientWidth - half - 4) + 'px';
    };
    const hide = () => { tip.hidden = true; cursor.style.visibility = 'hidden'; };
    svg.addEventListener('pointermove', show); svg.addEventListener('pointerdown', show);
    svg.addEventListener('pointerleave', hide); svg.addEventListener('pointercancel', hide);
  }

  function renderStatus() {
    $('status').className = failure ? 'error' : '';
    $('status').textContent = failure ? t.failed + failure : !data ? t.loading : !data.last_upload ? t.never :
      t.last + new Date(data.last_upload).toLocaleString(lang, {dateStyle: 'medium', timeStyle: 'short', hourCycle: 'h23'});
  }

  function render() {
    document.documentElement.lang = lang;
    $('title').textContent = t.title; $('note').textContent = t.averaged; $('backup').textContent = t.backup; $('language').setAttribute('aria-label', t.language);
    renderStatus();
    buttons($('ranges'), t.ranges, range, i => { range = i; render(); });
    $('charts').replaceChildren();
    if (!data) return;
    const users = Object.keys(data.users);
    if (!users.includes(user)) user = users[0];
    $('users').hidden = users.length < 2;
    buttons($('users'), users.map(u => t.user + ' ' + u), users.indexOf(user), i => { user = users[i]; localStorage.setItem('bf990-user', user); render(); });
    // All cards must be in the grid before the first chart measures its width.
    const cards = t.metrics.map(() => document.createElement('section'));
    $('charts').replaceChildren(...cards);
    t.metrics.forEach((title, i) => chart(cards[i], title, points(data.users[user] || [], i, range, localToday())));
  }

  async function load() {
    try {
      const response = await fetch('cgi/api.cgi', {cache: 'no-store'});
      if (!response.ok) throw new Error('HTTP ' + response.status);
      data = await response.json();
      failure = '';
    } catch (error) {
      failure = error.message;
    }
    render();
  }

  $('language').value = lang;
  $('language').onchange = event => { lang = event.target.value; t = TEXT[lang]; localStorage.setItem('bf990-language', lang); render(); };
  render();
  let width = innerWidth;
  addEventListener('resize', () => { if (innerWidth !== width) { width = innerWidth; render(); } });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) load(); });
  load();
}

if (typeof document !== 'undefined') startPage();
if (typeof module !== 'undefined') module.exports = {points, trend, axis, dayNumber};
