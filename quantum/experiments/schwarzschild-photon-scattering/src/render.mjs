import { count, left, peak, right } from './model.mjs';

const copper = '#ffab6e';
const blue = '#90cbff';
const reference = '#aca0c3';

function fit(canvas, width, height) {
  const ratio = Math.min(devicePixelRatio || 1, 2);
  const w = Math.round(width * ratio);
  const h = Math.round(height * ratio);
  if (canvas.width !== w) canvas.width = w;
  if (canvas.height !== h) canvas.height = h;
  const ctx = canvas.getContext('2d');
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  return ctx;
}

function line(ctx, x1, y1, x2, y2) {
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
}

function circle(ctx, x, y, radius) {
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, Math.PI * 2);
}

function drawBlackHole(ctx, x, y, r) {
  const glow = ctx.createRadialGradient(x, y, r * .64, x + r * .08, y, r * 2.4);
  glow.addColorStop(0, '#2a103d00');
  glow.addColorStop(.23, '#d473ff21');
  glow.addColorStop(.48, '#a157f513');
  glow.addColorStop(1, '#35134a00');
  ctx.fillStyle = glow;
  ctx.fillRect(x - 3 * r, y - 3 * r, 6 * r, 6 * r);

  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(-.16);
  for (let index = 0; index < 28; index++) {
    const fraction = index / 27;
    const radius = r * (1.05 + fraction * 1.55);
    ctx.strokeStyle = `rgba(${240 - 48 * fraction}, ${128 - 32 * fraction}, ${124 + 63 * fraction}, ${.19 * (1 - fraction) ** 1.7})`;
    ctx.lineWidth = 1 + (1 - fraction) * 2;
    ctx.beginPath();
    ctx.ellipse(0, 0, radius, radius * (.31 + .14 * fraction), 0, 0, 2 * Math.PI);
    ctx.stroke();
  }
  ctx.restore();

  const shade = ctx.createRadialGradient(x, y, r * .82, x, y, r * 1.14);
  shade.addColorStop(0, '#020207');
  shade.addColorStop(.6, '#030307');
  shade.addColorStop(.8, '#925f8266');
  shade.addColorStop(1, '#9b75cb00');
  ctx.fillStyle = shade;
  circle(ctx, x, y, r * 1.14);
  ctx.fill();

  const rim = ctx.createLinearGradient(x - r, y + r, x + r, y - r);
  rim.addColorStop(0, '#7537677f');
  rim.addColorStop(.22, '#b7588d');
  rim.addColorStop(.47, '#ffaf75');
  rim.addColorStop(.68, '#ffe0a6');
  rim.addColorStop(1, '#7a416d74');
  ctx.shadowColor = '#fca56f';
  ctx.shadowBlur = 11;
  ctx.strokeStyle = rim;
  ctx.lineWidth = 1.8;
  circle(ctx, x, y, r * 1.03);
  ctx.stroke();
  ctx.shadowBlur = 0;

  ctx.strokeStyle = '#f2946c88';
  ctx.lineWidth = 1.3;
  ctx.beginPath();
  ctx.ellipse(x, y, r * 1.9, r * .54, -.16, .12, Math.PI - .04);
  ctx.stroke();
}

function backdrop(ctx, width, height, start, end, center, axis) {
  const atmosphere = ctx.createRadialGradient(center, height * .27, 1, center, height * .31, width * .7);
  atmosphere.addColorStop(0, '#201632');
  atmosphere.addColorStop(.38, '#131022');
  atmosphere.addColorStop(1, '#080910');
  ctx.fillStyle = atmosphere;
  ctx.fillRect(0, 0, width, height);

  let seed = 138;
  const random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 2 ** 32);
  for (let i = 0; i < 180; i++) {
    const x = random() * width;
    const y = random() * height * .59;
    const size = .45 + random() * .8;
    ctx.fillStyle = `rgba(203,193,237,${.06 + random() ** 2 * .48})`;
    ctx.fillRect(x, y, size, size);
  }

  drawBlackHole(ctx, center, height * .29, Math.min(width * .109, height * .153));

  const rulerGlow = ctx.createLinearGradient(start, 0, end, 0);
  rulerGlow.addColorStop(0, '#ffab6e09');
  rulerGlow.addColorStop(.5, '#dbaeef18');
  rulerGlow.addColorStop(1, '#90cbff0a');
  ctx.fillStyle = rulerGlow;
  ctx.fillRect(start, axis - height * .225, end - start, height * .45);
  ctx.strokeStyle = '#9e98b734';
  ctx.lineWidth = 1;
  line(ctx, start, axis, end, axis);
  for (let index = 0; index <= 14; index++) {
    const x = start + (end - start) * index / 14;
    line(ctx, x, axis - 3, x, axis + 3);
  }

  ctx.strokeStyle = '#f6b78662';
  ctx.setLineDash([4, 5]);
  line(ctx, center, height * .484, center, axis + height * .225);
  ctx.setLineDash([]);
  ctx.fillStyle = '#efb588';
  ctx.font = '11px system-ui';
  ctx.textBaseline = 'alphabetic';
  ctx.textAlign = 'center';
  ctx.fillText('Curvature barrier', center, height * .472);
  ctx.fillStyle = '#c6b9cf';
  ctx.textAlign = 'left';
  ctx.fillText('← Toward horizon', start, height - 12);
  ctx.textAlign = 'right';
  ctx.fillText('Toward distant observer →', end, height - 12);
}

export function sceneRenderer(canvas) {
  const background = document.createElement('canvas');
  let lastWidth = 0;
  let lastHeight = 0;
  let lastRatio = 0;
  return function draw(real, imaginary, normalization) {
    const { width, height } = canvas.getBoundingClientRect();
    if (!width || !height) return;
    const ctx = fit(canvas, width, height);
    const start = 18;
    const end = width - 18;
    const at = i => start + i * (end - start) / (count - 1);
    const center = start + (end - start) * (peak - left) / (right - left);
    const axis = height * .71;
    const gain = height * .083 / normalization;

    if (width !== lastWidth || height !== lastHeight || devicePixelRatio !== lastRatio) {
      const backgroundContext = fit(background, width, height);
      backdrop(backgroundContext, width, height, start, end, center, axis);
      lastWidth = width;
      lastHeight = height;
      lastRatio = devicePixelRatio;
    }
    ctx.clearRect(0, 0, width, height);
    ctx.drawImage(background, 0, 0, width, height);

    const amplitude = real.map((value, i) => gain * Math.hypot(value, imaginary[i]));
    const palette = ctx.createLinearGradient(start, 0, end, 0);
    palette.addColorStop(0, copper);
    palette.addColorStop(.46, '#ffc59c');
    palette.addColorStop(.52, '#dbc8ff');
    palette.addColorStop(1, blue);

    ctx.beginPath();
    ctx.moveTo(at(0), axis - amplitude[0]);
    for (let i = 1; i < count; i++) ctx.lineTo(at(i), axis - amplitude[i]);
    for (let i = count - 1; i >= 0; i--) ctx.lineTo(at(i), axis + amplitude[i]);
    ctx.closePath();
    ctx.globalAlpha = .15;
    ctx.fillStyle = palette;
    ctx.fill();
    ctx.globalAlpha = .64;
    ctx.strokeStyle = palette;
    ctx.lineWidth = 1;
    ctx.stroke();
    ctx.globalAlpha = 1;

    ctx.beginPath();
    ctx.moveTo(at(0), axis - real[0] * gain);
    for (let i = 1; i < count; i++) ctx.lineTo(at(i), axis - real[i] * gain);
    ctx.strokeStyle = palette;
    ctx.lineWidth = 1.65;
    ctx.shadowColor = '#a6b5ff';
    ctx.shadowBlur = 8;
    ctx.stroke();
    ctx.shadowBlur = 0;
  };
}

export function drawArrival(canvas, points) {
  const { width, height } = canvas.getBoundingClientRect();
  if (!width || !height) return;
  const ctx = fit(canvas, width, height);
  const x = i => 4 + (width - 8) * i / (points.length - 1);
  const y = value => height - 7 - value * (height - 14);
  ctx.clearRect(0, 0, width, height);
  ctx.lineWidth = 1;
  ctx.strokeStyle = '#38354d';
  for (const value of [0, .5, 1]) line(ctx, x(0), y(value), x(points.length - 1), y(value));
  line(ctx, x((points.length - 1) / 2), y(0), x((points.length - 1) / 2), y(1));

  for (const [column, color] of [[0, reference], [1, blue]]) {
    ctx.beginPath();
    ctx.moveTo(x(0), y(points[0][column]));
    for (let i = 1; i < points.length; i++) ctx.lineTo(x(i), y(points[i][column]));
    ctx.lineWidth = 2;
    ctx.strokeStyle = color;
    if (column === 0) ctx.setLineDash([4, 4]);
    ctx.stroke();
    ctx.setLineDash([]);
  }
}
