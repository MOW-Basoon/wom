// Input is an array of [layout, raw registry text, raw record text] triples.
// Only the outer envelope is decoded as an array. Each document stays text.
import { readFileSync } from 'node:fs';

const shared = 'measure unit window roster order pre post_a post_b frame missing claim batch'.split(' ');
const layouts = new Map([
  ['shared', shared],
  ['js', 'question baseUnit lookback idSpace direction yes0 yes1A yes1B target unknowns kind note'.split(' ')],
  ['db', 'item den_unit period id_family time_dir early_y late_a late_b people na target export_tag'.split(' ')]
]);

// A small flat record protocol. Read string tokens individually, including escapes.
// Keep every name, even when the spelling differs only by a Unicode escape.
function members(raw) {
  if (typeof raw !== 'string' || raw.includes('\0')) throw new SyntaxError();
  const literal = /"(?:[^"\\\u0000-\u001f]|\\(?:["\\/bfnrt]|u[\da-fA-F]{4}))*"/y;
  const scalar = /(?:null|true|false|-?(?:0|[1-9]\d*)(?:\.\d+)?(?:[eE][+-]?\d+)?)/y;
  let i = 0;
  function space() {
    while (i < raw.length && ' \t\r\n'.includes(raw[i])) i++;
  }
  function take(c) {
    space();
    if (raw[i] !== c) throw new SyntaxError();
    i++;
    space();
  }
  function token(pattern) {
    pattern.lastIndex = i;
    const found = pattern.exec(raw);
    if (!found) throw new SyntaxError();
    i = pattern.lastIndex;
    return JSON.parse(found[0]);
  }
  const pairs = [];
  take('{');
  if (raw[i] !== '}') {
    for (;;) {
      const key = token(literal);
      take(':');
      pairs.push([key, token(raw[i] === '"' ? literal : scalar)]);
      space();
      if (raw[i] === '}') break;
      take(',');
    }
  }
  take('}');
  if (i !== raw.length) throw new SyntaxError();
  return pairs;
}

const reject = reason => [0, 0, 0, reason];
function inspect([layout, registry, incoming]) {
  const names = layouts.get(layout);
  if (!names) return reject('layout');
  let sides;
  try {
    sides = [members(registry), members(incoming)];
  } catch (e) {
    if (!(e instanceof SyntaxError)) throw e;
    return reject('invalid');
  }
  for (const pairs of sides) {
    const keys = pairs.map(([key]) => key);
    if (keys.length !== new Set(keys).size) return reject('duplicate-key');
  }
  const all = sides.flat();
  if (all.some(([k]) => !names.includes(k))) return reject('unknown-key');
  if (all.some(([, v]) => typeof v !== 'string')) return reject('value-type');

  const [reference, row] = sides.map(pairs => new Map(pairs));
  const required = names.slice(0, -1);
  if (required.some(k => !reference.has(k) || !row.has(k))) return reject('missing-field');
  const norm = (k, v) => k === names[2] && v === 'P30D' ? '30d' : v;
  const matches = required.every(k => norm(k, reference.get(k)) === norm(k, row.get(k)));
  const exact = names.every(k => reference.get(k) === row.get(k));
  return [1, +matches, +exact, matches ? 'ok' : 'mismatch'];
}

const packets = JSON.parse(readFileSync(0, 'utf8'));
console.log(JSON.stringify(packets.map(inspect)));
