import assert from 'node:assert/strict';
import { buildAtom, fockMultiplicity, ionOrbitals, neutralOrbitals, radialTable } from './atom.mjs';
import { elements } from './elements.mjs';
import { dot, faces, flow, group, normals } from './poincare.mjs';
import { maxwellAddress, numberField, sampledSupremum, thermalProjection, zeroHeights } from './preprint-model.mjs';

let maxRadialMassError = 0;
assert.equal(elements.length, 118);
for (const [index, element] of elements.entries()) {
  assert.equal(element.z, index + 1);
  assert.equal(Object.values(element.subshells).reduce((a, b) => a + b, 0), element.z);
  assert.equal(buildAtom(element, 'neutral', 'all', true, 64).count, element.z);
  for (const shell of neutralOrbitals(element)) {
    assert.ok(shell.charge > 0, element.symbol + ' ' + shell.label);
    maxRadialMassError = Math.max(maxRadialMassError, Math.abs(radialTable(shell.n, shell.l).mass - 1));
    const selected = buildAtom(element, 'neutral', shell.label, false, 16);
    assert.ok(selected.r90 > 0 && selected.radius > selected.r90);
    assert.ok(selected.points.every(point => point.coordinate.every(Number.isFinite)));
  }
  for (const [label, orbital] of Object.entries(ionOrbitals)) {
    const ion = buildAtom(element, 'ion', label, false, 16);
    assert.equal(ion.count, 1);
    assert.equal(ion.n, orbital.n);
    assert.ok(ion.energy < 0 && ion.r90 > 0 && ion.points.every(p => p.coordinate.every(Number.isFinite)));
  }
}
assert.ok(maxRadialMassError < 2e-8, maxRadialMassError);
assert.equal(neutralOrbitals(elements[0])[0].charge, 1);
assert.equal(neutralOrbitals(elements[1])[0].charge, 1.7);
assert.equal(elements[102].subshells['7p'], 1);
assert.equal(elements[108].subshells['6d'], 7);
assert.equal(elements[117].subshells['7p'], 6);
assert.equal(elements[117].estimatedConfiguration, true);

const plus = buildAtom(elements[0], 'ion', '2p+', false);
const minus = buildAtom(elements[0], 'ion', '2p-', false);
assert.deepEqual(plus.points, minus.points);
assert.equal(plus.current, -minus.current);
const hydrogenGround = buildAtom(elements[0], 'ion', '1s', false);
const lithiumGround = buildAtom(elements[2], 'ion', '1s', false);
assert.ok(Math.abs(hydrogenGround.r90 / lithiumGround.r90 - 3) < 1e-12);
assert.equal(lithiumGround.energy, 9 * hydrogenGround.energy);

assert.equal(group.length, 120);
assert.equal(faces.length, 12);
assert.ok(faces.every(face => face.points.length === 5));
assert.equal(faces.every(face => faces.filter(other => dot(face.normal, other.normal) < -1 + 1e-8).length === 1), true);
const plane = Math.tan(Math.PI / 10);
assert.ok(flow.length > 1000 && flow.every(({ a, b }) =>
  normals.every(normal => Math.max(dot(normal, a), dot(normal, b)) <= plane + 1e-8)));
assert.deepEqual(Array.from({ length: 13 }, (_, index) => fockMultiplicity(index + 1)),
  [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 13]);

const hydrogenField = numberField(1);
const heliumField = numberField(2);
assert.deepEqual(hydrogenField.phases, [1, 2]);
assert.deepEqual(hydrogenField.factors, []);
assert.deepEqual(heliumField.phases, [3]);
assert.ok(Number.isNaN(hydrogenField.field(0, 0)));
const hydrogenAt10 = 2 * Math.exp(-1.25) + Math.sin(1) + Math.sin(2)
  + (Math.cos(1) + Math.cos(2)) * Math.exp(-1);
assert.ok(Math.abs(hydrogenField.field(1, 0) - hydrogenAt10) < 1e-12);
const heliumAt01 = Math.exp(-1) + 1 + .5 * Math.cos(Math.PI - 3) * Math.exp(-.25)
  + .5 * Math.exp(-1) * Math.cos(2 * Math.PI + 2) + Math.exp(-1) * Math.cos(Math.log(2) + 3);
assert.ok(Math.abs(heliumField.field(0, 1) - heliumAt01) < 1e-12);
assert.deepEqual(numberField(118).factors, [{ prime: 2, power: 1 }, { prime: 59, power: 1 }]);
for (const { z } of elements) {
  const model = numberField(z);
  assert.equal(model.phases.length, [1, 3, 7, 15, 31, 63].includes(z) ? 2 : 1);
  assert.ok(model.factors.reduce((value, { prime, power }) => value * prime ** power, 1) === z);
  assert.ok(Number.isFinite(model.field(.3, -.4)));
}
assert.ok(sampledSupremum(hydrogenField) >= Math.abs(hydrogenAt10));
assert.ok(Math.abs(thermalProjection(1).wavelengthNm - 380) < 1e-10);
assert.ok(Math.abs(thermalProjection(.5427682002).wavelengthNm - 700) < 1e-5);
const upper = maxwellAddress(1, 1, 1);
const lower = maxwellAddress(1, 1, -1);
assert.ok(Math.abs(upper.energyMeV - 2 * 851.404967499694) < 1e-8);
assert.ok(Math.abs(upper.radius * 1e15 - .46353260) < 1e-8);
assert.equal(upper.phase, zeroHeights[0]);
assert.equal(upper.phase, -lower.phase);
assert.equal(upper.energyDensity, lower.energyDensity);

console.log(JSON.stringify({
  elements: elements.length, maxRadialMassError, oppositeCurrentMatchedCloud: true,
  groupOrder: group.length, cellFaces: faces.length, firstExcitedInvariantShell: 13,
  preprintPortrait: { hydrogenAt10, heliumAt01, hydrogenEnergyMeV: upper.energyMeV },
}, null, 2));
