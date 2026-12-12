import { buildAtom, fockMultiplicity, ionOrbitals, neutralOrbitals } from './atom.mjs';
import { elements } from './elements.mjs';
import {
  add, cellRadius, chart, dot, faces, flow, k, multiply, normals, seeds, times, unit,
} from './poincare.mjs';

const find = name => document.getElementById(name);
const element = find('element');
const basis = find('basis');
const orbital = find('orbital');
const average = find('average');
const phase = find('phase');
const atom = find('atom');
const cell = find('cell');
const atomCamera = { yaw: 22, pitch: 53 };
const cellCamera = { yaw: 24, pitch: 24 };
const radians = Math.PI / 180;
const fullTurn = 2 * Math.PI;
const cap = (x, a, b) => Math.max(a, Math.min(x, b));
const currentLabels = { 1: 'Current +φ', '-1': 'Current −φ', 0: 'Zero orbital current' };
const ionNames = {
  '2p+': '2p · m = +1', '2p-': '2p · m = −1', '2p0': '2p · m = 0',
  '2s': '2s · m = 0', '1s': '1s · m = 0',
};

const colorProbe = document.createElement('span');
colorProbe.hidden = true;
document.body.append(colorProbe);
function palette() {
  const tokens = ['ink', 'secondary', 'panel', 'density', 'core', 'electric', 'magnetic', 'seam'];
  return Object.fromEntries(tokens.map(name => {
    colorProbe.style.color = 'var(--' + name + ')';
    return [name, getComputedStyle(colorProbe).color];
  }));
}

function scene(canvas, camera, radius) {
  const ctx = canvas.getContext('2d');
  const { width, height } = canvas.getBoundingClientRect();
  const ratio = Math.min(devicePixelRatio || 1, 2);
  const w = Math.round(width * ratio);
  const h = Math.round(height * ratio);
  if (!w || !h) return null;
  if (canvas.width !== w) canvas.width = w;
  if (canvas.height !== h) canvas.height = h;
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.clearRect(0, 0, width, height);
  const scale = Math.min(width, height) * .42 / radius;
  const cy = Math.cos(camera.yaw * radians);
  const sy = Math.sin(camera.yaw * radians);
  const cp = Math.cos(camera.pitch * radians);
  const sp = Math.sin(camera.pitch * radians);
  function project([x, y, z]) {
    const rx = cy * x - sy * y;
    const ry = sy * x + cy * y;
    return [width / 2 + scale * rx, height / 2 - scale * (cp * z - sp * ry), cp * ry + sp * z];
  }
  return { ctx, project, height, scale, depthAxis: [sy * cp, cy * cp, sp] };
}

function segment(ctx, a, b) {
  ctx.beginPath();
  ctx.moveTo(a[0], a[1]);
  ctx.lineTo(b[0], b[1]);
  ctx.stroke();
}

function arrow(ctx, a, b, size) {
  const theta = Math.atan2(b[1] - a[1], b[0] - a[0]);
  segment(ctx, a, b);
  ctx.beginPath();
  ctx.moveTo(b[0] - size * Math.cos(theta - .53), b[1] - size * Math.sin(theta - .53));
  ctx.lineTo(b[0], b[1]);
  ctx.lineTo(b[0] - size * Math.cos(theta + .53), b[1] - size * Math.sin(theta + .53));
  ctx.stroke();
}

function distanceLabel(radius) {
  return Number(radius.toPrecision(3)).toString();
}

function drawAtom(colors) {
  const view = scene(atom, atomCamera, model.radius);
  if (!view) return;
  const { ctx, project, height, scale } = view;
  const points = model.points.map(({ coordinate, core }) => ({ pixel: project(coordinate), core }));
  points.sort((a, b) => a.pixel[2] - b.pixel[2]);
  for (const { pixel: [x, y, depth], core } of points) {
    ctx.fillStyle = core ? colors.core : colors.density;
    ctx.globalAlpha = cap(.23 + depth * scale / height * .38, .07, .44);
    ctx.fillRect(x, y, 1.7, 1.7);
  }
  ctx.globalAlpha = 1;
  if (model.current) {
    ctx.strokeStyle = colors.electric;
    ctx.lineWidth = 1.6;
    const charge = model.orbitalCharge;
    for (const z of [-1 / charge, 1 / charge]) {
      const r = 4.15 / charge;
      for (let step = 0; step < 6; step++) {
        const t = step * fullTurn / 6;
        const u = t + .27 * model.current;
        arrow(ctx, project([r * Math.cos(t), r * Math.sin(t), z]),
          project([r * Math.cos(u), r * Math.sin(u), z]), 5);
      }
    }
  }
  const center = project([0, 0, 0]);
  ctx.fillStyle = colors.ink;
  ctx.beginPath();
  ctx.arc(center[0], center[1], 3, 0, fullTurn);
  ctx.fill();
  const power = 10 ** Math.floor(Math.log10(model.radius / 3));
  const length = Math.floor(model.radius / (3 * power)) * power;
  const bar = length * scale;
  ctx.strokeStyle = colors.ink;
  ctx.lineWidth = 1;
  segment(ctx, [12, height - 13], [12 + bar, height - 13]);
  for (const x of [12, 12 + bar]) segment(ctx, [x, height - 16], [x, height - 10]);
  ctx.font = '12px system-ui, sans-serif';
  ctx.fillText(distanceLabel(length) + ' a₀', 13, height - 19);
}

function polygon(ctx, points) {
  ctx.beginPath();
  points.forEach((p, n) => n ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]));
  ctx.closePath();
}

function drawCell(colors) {
  const view = scene(cell, cellCamera, cellRadius * 1.05);
  if (!view) return;
  const { ctx, project, depthAxis } = view;
  function drawFaces(front) {
    for (const face of faces) {
      if ((dot(face.normal, depthAxis) > 0) !== front) continue;
      polygon(ctx, face.points.map(project));
      const marked = Math.abs(dot(face.normal, normals[0])) > 1 - 1e-8;
      ctx.fillStyle = marked ? colors.seam : colors.panel;
      ctx.globalAlpha = marked ? .12 : front ? .035 : .055;
      ctx.fill();
      ctx.strokeStyle = marked ? colors.seam : colors.secondary;
      ctx.lineWidth = marked ? 1.5 : 1;
      ctx.globalAlpha = front ? .68 : .30;
      ctx.stroke();
    }
    ctx.globalAlpha = 1;
  }
  drawFaces(false);
  ctx.strokeStyle = colors.density;
  ctx.lineWidth = 1.5;
  for (const part of flow) {
    const a = project(part.a);
    const b = project(part.b);
    ctx.globalAlpha = part.seedIndex === 0 ? .96 : cap(.48 + b[2] * .85, .25, .82);
    if (part.arrow) arrow(ctx, a, b, 4.4);
    else segment(ctx, a, b);
  }
  ctx.globalAlpha = 1;
  drawFaces(true);

  const tau = Number(phase.value) * radians;
  const q = seeds[0];
  const e = [0, Math.cos(tau), Math.sin(tau), 0];
  const b = [0, Math.sin(tau), -Math.cos(tau), 0];
  const origin = project(chart(q));
  ctx.lineWidth = 2.5;
  for (const [direction, fill] of [[e, colors.electric], [b, colors.magnetic], [times(k, -1), colors.density]]) {
    ctx.strokeStyle = fill;
    const end = chart(unit(add(q, times(multiply(q, direction), .18))));
    arrow(ctx, origin, project(end), 7);
  }
}

let frame = 0;
function scheduleDraw() {
  if (frame) return;
  frame = requestAnimationFrame(() => {
    frame = 0;
    const colors = palette();
    drawAtom(colors);
    drawCell(colors);
  });
}

function connectRotation(canvas, slider, camera) {
  slider.addEventListener('input', () => {
    camera.yaw = Number(slider.value);
    scheduleDraw();
  });
  let last;
  canvas.addEventListener('pointerdown', event => {
    last = [event.clientX, event.clientY];
    canvas.setPointerCapture(event.pointerId);
  });
  canvas.addEventListener('pointermove', event => {
    if (!last) return;
    camera.yaw = ((camera.yaw + (event.clientX - last[0]) * .64 + 540) % 360) - 180;
    camera.pitch = cap(camera.pitch + (event.clientY - last[1]) * .5, -80, 80);
    last = [event.clientX, event.clientY];
    slider.value = Math.round(camera.yaw);
    scheduleDraw();
  });
  canvas.addEventListener('lostpointercapture', () => { last = null; });
}

const superscript = value => String(value).replace(/[0-9]/g, digit => '⁰¹²³⁴⁵⁶⁷⁸⁹'[digit]);
const selectedElement = () => elements[Number(element.value) - 1];
const isIon = () => basis.value === 'ion';

function updateOrbitalOptions() {
  const prior = orbital.value;
  const options = isIon()
    ? Object.keys(ionOrbitals).map(name => new Option(ionNames[name], name))
    : [new Option('All occupied subshells', 'all'), ...neutralOrbitals(selectedElement()).map(({ label, count }) =>
      new Option(label + ' · ' + count + ' e⁻', label))];
  orbital.replaceChildren(...options);
  if (options.some(option => option.value === prior)) orbital.value = prior;
  find('orbital-label').textContent = isIon() ? 'Orbital' : 'Subshell';
}

let model;
function refreshAtom() {
  const data = selectedElement();
  const ion = isIon();
  const all = orbital.value === 'all';
  model = buildAtom(data, basis.value, orbital.value, average.checked);
  const count = model.count === 1 ? '1 electron' : model.count + ' electrons';
  const r90 = ' · 90% probability within ' + distanceLabel(model.r90) + ' a₀';
  if (ion) {
    const charge = data.z === 1 ? '' : superscript(data.z === 2 ? '' : data.z - 1) + '⁺';
    const energy = model.energy.toFixed(2).replace('-', '−');
    find('atom-read').textContent = data.symbol + charge + ' · ' + energy + ' eV' + r90 + ' · ' + currentLabels[model.current];
    find('configuration').textContent = 'Nonrelativistic point-Coulomb model';
  } else {
    const display = all ? 'Neutral atom' : average.checked ? 'Spherical average' : 'Representative m = 0 orbital';
    find('atom-read').textContent = display + ' · ' + count + r90;
    const configuration = Object.entries(data.subshells).map(([key, count]) => key + superscript(count)).join(' ');
    const source = data.estimatedConfiguration ? 'Modeled configuration' : 'Configuration';
    find('configuration').textContent = source + ' · ' + configuration;
  }
  const selectedSubshell = !ion && !all;
  const hasCore = model.points.some(point => point.core);
  find('average-control').hidden = !selectedSubshell;
  find('core-legend').hidden = !hasCore;
  find('current-legend').hidden = !model.current;
  find('density-label').textContent = hasCore ? 'Highest occupied principal shell' : 'Probability density';
  const n = ion ? model.n : 2;
  find('mode-read').textContent = 'One-electron Fock shell n = ' + n + ' · '
    + n ** 2 + ' spatial modes on S³ · ' + fockMultiplicity(n)
    + ' after the 2I average. First excited invariant shell n = 13 · 13 of 169 modes.';
  scheduleDraw();
}

element.replaceChildren(...elements.map(({ z, name, symbol }) => new Option(z + ' · ' + symbol + ' · ' + name, z)));
updateOrbitalOptions();
refreshAtom();
for (const control of [element, basis]) {
  control.addEventListener('change', () => {
    updateOrbitalOptions();
    refreshAtom();
  });
}
for (const control of [orbital, average]) control.addEventListener('change', refreshAtom);
phase.addEventListener('input', () => {
  find('phase-value').value = phase.value + '°';
  scheduleDraw();
});
connectRotation(atom, find('atom-angle'), atomCamera);
connectRotation(cell, find('cell-angle'), cellCamera);
const resize = new ResizeObserver(scheduleDraw);
resize.observe(atom);
resize.observe(cell);
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', scheduleDraw);
