// Numerical implementation of the Number field and Maxwell addresses in
// Anonymous, doi:10.5281/zenodo.24616012, printed pp. 1 and 17–20, 25.
const lightSpeed = 299792458;
const planck = 6.62607015e-34;
const boltzmann = 1.380649e-23;
const joulesPerMeV = 1.602176634e-13;
const epsilon0 = 8.8541878188e-12;
const tauGamma = Math.PI ** 4 / (30 * 1.2020569031595943);
const wavelengthConstant = planck * lightSpeed / (tauGamma * boltzmann);
const cmbTemperature = 2.726655515;
const visibleTemperature = wavelengthConstant / 380e-9;
const referenceEnergy = 120 * .51099895069 * 137.035999177 / Math.PI ** 2;
const hbar = planck / (2 * Math.PI);
const radius = 2 * hbar * lightSpeed / (referenceEnergy * joulesPerMeV);
const volume = Math.PI ** 2 * radius ** 3 / 60;
const omega = 2 * lightSpeed / radius;

// Positive imaginary parts of the first five standard tabulated zeta zeros.
export const zeroHeights = [
  14.134725141734695, 21.022039638771555, 25.01085758014569,
  30.424876125859513, 32.93506158773919,
];
const gaussian = x => Math.exp(-(x * x));

function factorsOf(number) {
  let rest = number;
  const factors = [];
  for (let prime = 2; prime * prime <= rest; prime++) {
    let power = 0;
    while (rest % prime === 0) {
      rest /= prime;
      power++;
    }
    if (power) factors.push({ prime, power });
  }
  if (rest > 1) factors.push({ prime: rest, power: 1 });
  return factors;
}

export function numberField(number) {
  const depth = Math.ceil(Math.log2(number + 1));
  const doubled = number === 2 ** depth - 1;
  const phases = doubled ? [number + depth - 1, number + depth] : [number + depth - 1];
  const meanPhase = (phases[0] + phases.at(-1)) / 2;
  const factors = factorsOf(number);
  const totalPower = factors.reduce((sum, factor) => sum + factor.power, 0);
  const logNumber = Math.log(number);
  const even = number % 2 === 0;

  function polar(r, theta) {
    const u = r * Math.cos(theta);
    const v = r * Math.sin(theta);
    const envelope = gaussian(r);
    const radial = envelope / (factors.length + 1) * factors.reduce((value, { prime, power }) =>
      value + Math.cos((power + 1) * Math.PI * r + prime), 0);
    let result = 0;
    for (const phase of phases) {
      const shifted = Math.hypot(u, v - (phase - meanPhase));
      const parity = even
        ? gaussian(shifted) + gaussian(shifted - 1)
        : u * gaussian(shifted) + Math.sin(theta + phase) * gaussian(r - 1);
      const harmonic = factors.reduce((value, { prime, power }, i) => {
        const ring = (i + 1) / (factors.length + 1);
        return value + power / (totalPower + 1) * Math.cos(prime * theta - phase) * gaussian(r - ring);
      }, 0);
      result += parity + harmonic + radial + Math.cos(logNumber + phase) * envelope;
    }
    return result;
  }

  return {
    number, phases, factors, polar,
    field: (u, v) => u === 0 && v === 0 ? NaN : polar(Math.hypot(u, v), Math.atan2(v, u)),
  };
}

export function sampledSupremum(model, angularSteps = 1024, radialSteps = 96) {
  let peak = 0;
  for (let i = 0; i < angularSteps; i++) {
    const theta = 2 * Math.PI * i / angularSteps;
    const edge = 1 / Math.max(Math.abs(Math.cos(theta)), Math.abs(Math.sin(theta)));
    // r = 0 samples the directional limit at the puncture.
    for (let j = 0; j <= radialSteps; j++) {
      peak = Math.max(peak, Math.abs(model.polar(edge * j / radialSteps, theta)));
    }
  }
  return peak;
}

export function thermalProjection(value) {
  const q = Math.max(0, Math.min(1, value));
  const temperature = cmbTemperature + q * (visibleTemperature - cmbTemperature);
  return { temperature, wavelengthNm: 1e9 * wavelengthConstant / temperature };
}

export function maxwellAddress(number, zeroIndex, sign) {
  const phase = sign * zeroHeights[zeroIndex - 1] / number;
  const energyMeV = referenceEnergy * (1 + 1 / number);
  const energyDensity = energyMeV * joulesPerMeV / volume;
  const electricField = Math.sqrt(energyDensity / epsilon0);
  return {
    phase, phaseDegrees: ((phase * 180 / Math.PI) % 360 + 360) % 360,
    energyMeV, radius, omega, volume, energyDensity, electricField,
  };
}
