// Exact quaternion relations evaluated in double precision for display.
const phi = (1 + Math.sqrt(5)) / 2;
const identity = [1, 0, 0, 0];
const i = [0, 1, 0, 0];
export const k = [0, 0, 0, 1];

export const dot = (a, b) => a.reduce((sum, x, n) => sum + x * b[n], 0);
export const add = (a, b) => a.map((x, n) => x + b[n]);
const subtract = (a, b) => a.map((x, n) => x - b[n]);
export const times = (a, factor) => a.map(x => x * factor);
const norm = a => Math.hypot(...a);
export const unit = a => times(a, 1 / norm(a));
function cross([x, y, z], [a, b, c]) {
  return [y*c-z*b, z*a-x*c, x*b-y*a];
}
export function multiply([w, x, y, z], [a, b, c, d]) {
  return [
    w*a-x*b-y*c-z*d, w*b+x*a+y*d-z*c,
    w*c-x*d+y*a+z*b, w*d+x*c-y*b+z*a
  ];
}
const inverse = ([w, x, y, z]) => [w, -x, -y, -z];
function quaternionGroup() {
  const generators = [i, [0.5, -phi / 2, 1 / (2 * phi), 0]];
  const group = [identity];
  for (let n = 0; n < group.length; n++) {
    for (const generator of generators) {
      const q = unit(multiply(group[n], generator));
      if (group.every(g => dot(q, g) < 1 - 1e-10)) group.push(q);
    }
    if (group.length > 120) throw Error('Quaternion closure exceeded order 120.');
  }
  if (group.length !== 120) throw Error('Quaternion closure did not reach order 120.');
  return group;
}

export const group = quaternionGroup();
const nearest = group.filter(q => Math.abs(q[0] - phi / 2) < 1e-10);
export const normals = nearest.map(q => unit(q.slice(1)));
const plane = Math.tan(Math.PI / 10);
export const chart = q => times(q.slice(1), 1 / q[0]);
function cellFaces() {
  const vertices = [];
  for (let a = 0; a < normals.length; a++) {
    for (let b = a + 1; b < normals.length; b++) {
      for (let c = b + 1; c < normals.length; c++) {
        const [u, v, w] = [normals[a], normals[b], normals[c]];
        const determinant = dot(u, cross(v, w));
        if (Math.abs(determinant) < 1e-8) continue;
        const point = times(add(add(cross(v,w), cross(w,u)), cross(u,v)), plane / determinant);
        if (normals.every(n => dot(n, point) <= plane + 1e-8)
            && vertices.every(v => norm(subtract(point, v)) > 1e-8)) vertices.push(point);
      }
    }
  }
  if (vertices.length !== 20 || normals.length !== 12) throw Error('Unexpected dodecahedral cell.');
  const faces = normals.map(normal => {
    const points = vertices.filter(point => Math.abs(dot(normal, point) - plane) < 1e-8);
    const center = times(normal, plane);
    const ex = unit(subtract(points[0], center)), ey = cross(normal, ex);
    points.sort((a,b) => Math.atan2(dot(a,ey),dot(a,ex)) - Math.atan2(dot(b,ey),dot(b,ex)));
    if (points.length !== 5) throw Error('Unexpected dodecahedral face.');
    return { normal, points };
  });
  return { faces, radius: norm(vertices[0]) };
}
export const { faces, radius: cellRadius } = cellFaces();
function reduce(q) {
  let index = 0, best = -2;
  group.forEach((g, candidate) => {
    const d = dot(q, g);
    if (d > best) { index = candidate; best = d; }
  });
  return { index, q: multiply(inverse(group[index]), q) };
}
export const seeds = [
  [1, .10, .04, .03], [1, -.15, .19, .04], [1, .16, -.12, .05],
  [1, .02, .25, -.08], [1, -.22, -.17, .08], [1, .22, .16, .03],
  [1, -.05, -.20, .02], [1, .05, .10, -.10]
].map(unit);
function flowSegments() {
  const segments = [];
  for (const [seedIndex, seed] of seeds.entries()) {
    let previous;
    const at = t => reduce(multiply(seed, [Math.cos(t), 0, 0, -Math.sin(t)]));
    for (let step = 0; step <= 240; step++) {
      const t = Math.PI * step / 240;
      const current = at(t);
      if (previous && previous.index === current.index) {
        segments.push({ a: chart(previous.q), b: chart(current.q), seedIndex, arrow: step % 22 === 11 });
      }
      previous = current;
    }
  }
  return segments;
}
export const flow = flowSegments();
