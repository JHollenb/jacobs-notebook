const radians = Math.PI / 180;
const cap = (x, a, b) => Math.max(a, Math.min(x, b));

export function scene(canvas, camera, radius) {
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

export function segment(ctx, a, b) {
  ctx.beginPath();
  ctx.moveTo(a[0], a[1]);
  ctx.lineTo(b[0], b[1]);
  ctx.stroke();
}

export function polygon(ctx, points) {
  ctx.beginPath();
  points.forEach((p, n) => n ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]));
  ctx.closePath();
}

export function connectRotation(canvas, slider, camera, redraw) {
  slider.addEventListener('input', () => {
    camera.yaw = Number(slider.value);
    redraw();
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
    redraw();
  });
  canvas.addEventListener('lostpointercapture', () => { last = null; });
}
