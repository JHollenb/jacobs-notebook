import { elements } from './elements.mjs';
import { element } from './element-select.mjs';
import { maxwellAddress, numberField, sampledSupremum, thermalProjection, zeroHeights } from './preprint-model.mjs';
import { mountPreprintPanels } from './preprint-panels.mjs';
import { connectRotation, polygon, scene, segment } from './scene.mjs';

mountPreprintPanels();
const find = id => document.getElementById(id);
const height = find('height');
const color = find('color');
const zero = find('zero');
const sign = find('sign');
const portrait = find('portrait');
const inspect = find('inspect');
const maxwellPhase = find('phase');
const standaloneLink = find('preprint-only');
const combinedLink = find('combined-view');
const camera = { yaw: 31, pitch: 46 };
const gridSteps = 104;
const wavelengthStops = [
  [380, 119, 72, 251], [445, 55, 101, 235], [505, 49, 173, 146],
  [570, 213, 203, 54], [635, 238, 111, 46], [700, 217, 63, 62],
];

zero.replaceChildren(...zeroHeights.map((gamma, index) => new Option(
  'γ' + (index + 1) + ' ≈ ' + gamma.toFixed(4), index + 1)));

const colorProbe = document.createElement('span');
colorProbe.hidden = true;
document.body.append(colorProbe);
function cssColor(name) {
  colorProbe.style.color = 'var(--' + name + ')';
  return getComputedStyle(colorProbe).color;
}

function rgb(wavelength, infrared) {
  if (wavelength > 700) return infrared;
  const upper = Math.max(1, wavelengthStops.findIndex(stop => wavelength <= stop[0]));
  const low = wavelengthStops[upper - 1];
  const high = wavelengthStops[upper];
  const t = (wavelength - low[0]) / (high[0] - low[0]);
  const channels = low.slice(1).map((value, i) => Math.round(value + t * (high[i + 1] - value)));
  return 'rgb(' + channels.join(',') + ')';
}

let tiles = [];
let frame = 0;
function sample() {
  const atom = elements[Number(element.value) - 1];
  const model = numberField(atom.z);
  const normalization = sampledSupremum(model);
  const grid = Array.from({ length: gridSteps + 1 }, (_, i) => {
    const u = 2 * i / gridSteps - 1;
    return Array.from({ length: gridSteps + 1 }, (_, j) => {
      const v = 2 * j / gridSteps - 1;
      return [u, v, model.field(u, v) / normalization];
    });
  });
  tiles = [];
  for (let i = 0; i < gridSteps; i++) {
    for (let j = 0; j < gridSteps; j++) {
      const corners = [grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]];
      if (corners.some(point => !Number.isFinite(point[2]))) continue;
      const value = corners.reduce((sum, point) => sum + point[2], 0) / 4;
      tiles.push({ corners, value, wavelength: thermalProjection(Math.abs(value)).wavelengthNm });
    }
  }
  const superscripts = '⁰¹²³⁴⁵⁶⁷⁸⁹';
  const factors = model.factors.map(({ prime, power }) => prime + (
    power === 1 ? '' : String(power).replace(/[0-9]/g, digit => superscripts[digit])
  )).join(' × ');
  find('field-read').textContent = atom.name + ' · n = ' + atom.z + ' · '
    + (factors || 'No prime factors') + ' · Phase labels ' + model.phases.join(', ')
    + ' · Sampled max |Fₙ| ≈ ' + normalization.toFixed(4);
  updateAddress();
  scheduleDraw();
}

function updateAddress() {
  const number = Number(element.value);
  const address = maxwellAddress(number, Number(zero.value), Number(sign.value));
  find('address-phase').textContent = address.phase.toFixed(6) + ' rad';
  find('energy').textContent = address.energyMeV.toFixed(6) + ' MeV';
  find('amplitude').textContent = address.electricField.toExponential(4) + ' V/m';
  find('radius').textContent = (address.radius * 1e15).toFixed(8) + ' fm';
  inspect.href = 'index.html?' + new URLSearchParams({
    element: number, phase: address.phaseDegrees,
  }) + '#cell-heading';
  if (standaloneLink) standaloneLink.href = 'preprint.html?element=' + number;
  if (combinedLink) combinedLink.href = 'index.html?element=' + number;
}

function draw() {
  const view = scene(portrait, camera, 1.51);
  if (!view) return;
  const { ctx, project } = view;
  const thermal = color.value === 'thermal';
  const fold = height.value === 'absolute';
  const ink = cssColor('ink');
  const page = cssColor('page');
  const secondary = cssColor('secondary');
  const infrared = cssColor('core');
  const positive = cssColor('density');
  const negative = cssColor('electric');
  const floor = fold ? -.15 : -.77;
  ctx.lineWidth = 1;
  ctx.strokeStyle = cssColor('border');
  for (let i = 0; i <= 8; i++) {
    const v = i / 4 - 1;
    segment(ctx, project([-1, v, floor]), project([1, v, floor]));
    segment(ctx, project([v, -1, floor]), project([v, 1, floor]));
  }
  ctx.strokeStyle = secondary;
  segment(ctx, project([-1, -1, floor]), project([1.07, -1, floor]));
  segment(ctx, project([-1, -1, floor]), project([-1, 1.07, floor]));

  const projected = tiles.map(tile => {
    const points = tile.corners.map(([u, v, z]) => project([u, v, .72 * (fold ? Math.abs(z) : z)]));
    return { tile, points, depth: points.reduce((sum, point) => sum + point[2], 0) };
  });
  projected.sort((a, b) => a.depth - b.depth);
  ctx.lineWidth = .45;
  for (const { tile, points } of projected) {
    const fill = thermal ? rgb(tile.wavelength, infrared) : tile.value >= 0 ? positive : negative;
    polygon(ctx, points);
    ctx.fillStyle = fill;
    ctx.strokeStyle = fill;
    ctx.fill();
    ctx.stroke();
    const [a, b, c, d] = tile.corners.map(point => fold ? Math.abs(point[2]) : point[2]);
    const variation = (b + c - a - d) * 10 + (d + c - a - b) * 6;
    ctx.globalAlpha = Math.min(.4, Math.abs(variation));
    ctx.fillStyle = variation < 0 ? ink : page;
    ctx.fill();
    ctx.globalAlpha = 1;
  }
  ctx.font = '13px system-ui, sans-serif';
  ctx.fillStyle = ink;
  const x = project([1.16, -1, floor]);
  const y = project([-1, 1.16, floor]);
  ctx.fillText('u', x[0], x[1]);
  ctx.fillText('v', y[0], y[1]);
}

function scheduleDraw() {
  if (frame) return;
  frame = requestAnimationFrame(() => {
    frame = 0;
    draw();
  });
}

element.addEventListener('change', sample);
zero.addEventListener('change', updateAddress);
sign.addEventListener('change', updateAddress);
if (maxwellPhase) {
  inspect.textContent = 'Apply phase to Maxwell flow';
  inspect.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    maxwellPhase.value = new URL(inspect.href).searchParams.get('phase');
    maxwellPhase.dispatchEvent(new Event('input'));
    const heading = find('cell-heading');
    heading.focus({ preventScroll: true });
    heading.scrollIntoView({ block: 'start' });
  });
}
height.addEventListener('change', scheduleDraw);
color.addEventListener('change', () => {
  find('thermal-key').hidden = color.value !== 'thermal';
  find('signed-key').hidden = color.value !== 'signed';
  scheduleDraw();
});
connectRotation(portrait, find('portrait-angle'), camera, scheduleDraw);
new ResizeObserver(scheduleDraw).observe(portrait);
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', scheduleDraw);
sample();
