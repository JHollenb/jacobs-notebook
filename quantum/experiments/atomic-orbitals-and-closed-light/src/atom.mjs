const orbitalLetters = 'spdf';
const factorial = [1];
for (let n = 1; n <= 14; n++) factorial[n] = factorial[n - 1] * n;

export const ionOrbitals = {
  '2p+': { n: 2, l: 1, m: 1 },
  '2p-': { n: 2, l: 1, m: -1 },
  '2p0': { n: 2, l: 1, m: 0 },
  '2s': { n: 2, l: 0, m: 0 },
  '1s': { n: 1, l: 0, m: 0 },
};

function slaterGroup(n, l) {
  return 4 * n + (l < 2 ? 0 : l);
}

export function neutralOrbitals(element) {
  const orbitals = Object.entries(element.subshells).map(([label, count]) => ({
    label, count, n: Number(label[0]), l: orbitalLetters.indexOf(label[1]),
  }));
  return orbitals.map(orbital => {
    const { n, l } = orbital;
    const group = slaterGroup(n, l);
    let screening = 0;
    for (const other of orbitals) {
      const comparison = slaterGroup(other.n, other.l) - group;
      if (comparison > 0) continue;
      if (comparison === 0) {
        screening += (other.count - Number(other === orbital)) * (n === 1 ? 0.30 : 0.35);
      } else {
        screening += other.count * (l < 2 && other.n === n - 1 ? 0.85 : 1);
      }
    }
    return { ...orbital, charge: element.z - screening };
  });
}

function laguerre(degree, alpha, x) {
  if (degree === 0) return 1;
  let before = 1;
  let current = 1 + alpha - x;
  for (let j = 1; j < degree; j++) {
    const next = ((2 * j + alpha + 1 - x) * current - (j + alpha) * before) / (j + 1);
    before = current;
    current = next;
  }
  return current;
}

const step = 0.025;
const end = 100;
const radialTables = new Map();

export function radialTable(n, l) {
  const key = n + ':' + l;
  if (radialTables.has(key)) return radialTables.get(key);
  const degree = n - l - 1;
  const weight = factorial[degree] / (2 * n * factorial[n + l]);
  const cumulative = new Float64Array(Math.round(end / step) + 1);
  let previous = 0;
  for (let j = 1; j < cumulative.length; j++) {
    const x = j * step;
    const density = weight * Math.exp(-x) * x ** (2 * l + 2) * laguerre(degree, 2 * l + 1, x) ** 2;
    cumulative[j] = cumulative[j - 1] + step * (previous + density) / 2;
    previous = density;
  }
  const mass = cumulative.at(-1);
  for (let j = 1; j < cumulative.length; j++) cumulative[j] /= mass;
  const table = { cumulative, mass };
  radialTables.set(key, table);
  return table;
}

function quantile({ cumulative }, probability) {
  let low = 0;
  let high = cumulative.length - 1;
  while (high - low > 1) {
    const mid = (low + high) >> 1;
    if (cumulative[mid] >= probability) high = mid;
    else low = mid;
  }
  const fraction = (probability - cumulative[low]) / (cumulative[high] - cumulative[low]);
  return step * (low + fraction);
}

function radialCdf(shell, radius) {
  const x = radius / shell.scaling / step;
  const cumulative = shell.table.cumulative;
  if (x >= cumulative.length - 1) return 1;
  const j = Math.floor(x);
  return cumulative[j] + (x - j) * (cumulative[j + 1] - cumulative[j]);
}

function preparedShell(shell) {
  return {
    ...shell, table: radialTable(shell.n, shell.l), scaling: shell.n / (2 * shell.charge),
  };
}

function mixtureQuantile(shells, count, probability) {
  let low = 0;
  let high = Math.max(...shells.map(s => s.scaling * quantile(s.table, .9999)));
  for (let i = 0; i < 42; i++) {
    const radius = (low + high) / 2;
    const cdf = shells.reduce((sum, s) => sum + s.count * radialCdf(s, radius), 0) / count;
    if (cdf < probability) low = radius;
    else high = radius;
  }
  return (low + high) / 2;
}

function legendre(l, u) {
  if (l === 0) return 1;
  let before = 1;
  let current = u;
  for (let j = 1; j < l; j++) {
    const next = ((2 * j + 1) * u * current - j * before) / (j + 1);
    before = current;
    current = next;
  }
  return current;
}

function polarCosine(shell, spherical, random) {
  let u = 2 * random() - 1;
  if (spherical || shell.l === 0) return u;
  if (shell.m) {
    while (random() > 1 - u * u) u = 2 * random() - 1;
  } else {
    while (random() > legendre(shell.l, u) ** 2) u = 2 * random() - 1;
  }
  return u;
}

export function buildAtom(element, basis, selection, spherical, sampleSize = 4200) {
  const ion = basis === 'ion';
  const available = ion
    ? [{ ...ionOrbitals[selection], charge: element.z, count: 1 }]
    : neutralOrbitals(element);
  const selected = ion || selection === 'all'
    ? available
    : available.filter(shell => shell.label === selection);
  const outerN = Math.max(...available.map(shell => shell.n));
  const shells = selected.map(preparedShell);
  const count = shells.reduce((sum, shell) => sum + shell.count, 0);
  const r90 = mixtureQuantile(shells, count, .90);
  const radius = mixtureQuantile(shells, count, .975);
  let seed = 37119;
  function random() {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return (seed + 0.5) / 4294967296;
  }
  const points = [];
  for (let n = 0; n < sampleSize; n++) {
    // Stratifying the shell choice keeps even a single occupied valence orbital visible.
    let slot = (n + .5) * count / sampleSize;
    let shell = shells[0];
    for (const candidate of shells) {
      shell = candidate;
      if (slot < candidate.count) break;
      slot -= candidate.count;
    }
    const r = shell.scaling * quantile(shell.table, random());
    const u = polarCosine(shell, !ion && (selection === 'all' || spherical), random);
    const theta = 2 * Math.PI * random();
    const transverse = r * Math.sqrt(1 - u * u);
    points.push({
      coordinate: [transverse * Math.cos(theta), transverse * Math.sin(theta), r * u],
      core: !ion && selection === 'all' && shell.n < outerN,
    });
  }
  const { n, m, charge } = shells[0];
  return {
    points, radius, r90, count, n,
    current: ion ? m : 0, orbitalCharge: charge,
    energy: ion ? -13.605693123 * (element.z / n) ** 2 : null,
  };
}

export function fockMultiplicity(n) {
  const degree = n - 1;
  let invariantMultiplicity = 0;
  for (const offset of [0, 30]) {
    for (let a = offset; a <= degree; a += 12) {
      if ((degree - a) % 20 === 0) invariantMultiplicity++;
    }
  }
  return n * invariantMultiplicity;
}
