export const left = -150;
export const right = 165;
export const spacing = .5;
export const count = 1 + (right - left) / spacing;
export const peak = 3 - 2 * Math.log(2);

function radialPotential(x, ell) {
  // With r = 2(1 + z), the tortoise coordinate gives z + log(z) = (x - 2)/2.
  const target = (x - 2) / 2;
  let z = target <= 1 ? Math.exp(target) : target - Math.log(target);
  for (let iteration = 0; iteration < 5; iteration++) {
    z -= (z + Math.log(z) - target) * z / (1 + z);
  }
  return ell * (ell + 1) * z / (4 * (1 + z) ** 3);
}

export function buildModes(receipt, substeps = 24) {
  const step = spacing / substeps;
  const factor = step ** 2 / 12;
  const steps = (count - 1) * substeps;
  const potential = Float64Array.from({ length: steps + 1 }, (_, i) => radialPotential(left + i * step, receipt.ell));
  const spectrum = receipt.spectrum;

  return spectrum.omega_M.map((omega, index) => {
    const [reflectedRe, reflectedIm] = spectrum.reflection_ell_8[index];
    const [transmittedRe, transmittedIm] = spectrum.transmission_ell_8[index];
    const re = new Float64Array(count);
    const im = new Float64Array(count);
    const square = omega ** 2;
    const coefficient = i => factor * (potential[i] - square);

    // Unit incidence fixes the horizon solution to T exp(-i ω x). The model
    // starts where V is negligible, then reconstructs the full radial mode.
    const phase = -omega * left;
    const cosine = Math.cos(phase);
    const sine = Math.sin(phase);
    let prevRe = transmittedRe * cosine - transmittedIm * sine;
    let prevIm = transmittedRe * sine + transmittedIm * cosine;
    const c = Math.cos(omega * step);
    const s = Math.sin(omega * step);
    let currRe = prevRe * c + prevIm * s;
    let currIm = prevIm * c - prevRe * s;
    re[0] = prevRe;
    im[0] = prevIm;

    // Numerov integration of ψ'' = (V - ω²)ψ for both quadratures.
    let previous = coefficient(0);
    let current = coefficient(1);
    for (let i = 2; i <= steps; i++) {
      const next = coefficient(i);
      const middle = 2 + 10 * current;
      const prior = 1 - previous;
      const denominator = 1 - next;
      const nextRe = (middle * currRe - prior * prevRe) / denominator;
      const nextIm = (middle * currIm - prior * prevIm) / denominator;
      prevRe = currRe;
      prevIm = currIm;
      currRe = nextRe;
      currIm = nextIm;
      previous = current;
      current = next;
      if (i % substeps === 0) {
        re[i / substeps] = currRe;
        im[i / substeps] = currIm;
      }
    }
    return { omega, re, im, reflectedRe, reflectedIm };
  });
}

export function preparePulse(modes, packet) {
  const center = packet.center_omega_M;
  const width = packet.rms_bandwidth_omega_M;
  const weights = modes.map(({ omega }, i) => {
    const endpoint = i === 0 || i === modes.length - 1;
    return Math.exp(-.5 * ((omega - center) / width) ** 2) * (endpoint ? .5 : 1);
  });
  const normalizer = Math.sqrt(weights.reduce((sum, weight) => sum + weight, 0));
  return modes.flatMap((mode, i) => {
    const amplitude = Math.sqrt(weights[i]) / normalizer;
    return amplitude > 1e-10 ? [{ ...mode, amplitude }] : [];
  });
}

export function samplePulse(pulse, time, real, imaginary) {
  real.fill(0);
  imaginary.fill(0);
  for (const { omega, re, im, amplitude } of pulse) {
    const cosine = amplitude * Math.cos(omega * time);
    const sine = amplitude * Math.sin(omega * time);
    for (let i = 0; i < count; i++) {
      real[i] += re[i] * cosine + im[i] * sine;
      imaginary[i] += im[i] * cosine - re[i] * sine;
    }
  }
}

export function arrivalSamples(pulse, packet, size) {
  const halfWindow = 62;
  const delay = packet.reference_delay_over_M;
  // Removing the common carrier leaves the intensity unchanged. The two curves
  // have equal total probability after dividing out the return probability.
  const points = Array.from({ length: size }, (_, i) => {
    const offset = (2 * i / (size - 1) - 1) * halfWindow;
    let reference = 0;
    let returnedRe = 0;
    let returnedIm = 0;
    for (const { omega, amplitude, reflectedRe, reflectedIm } of pulse) {
      const frequency = omega - packet.center_omega_M;
      reference += amplitude * Math.cos(frequency * offset);
      const cosine = amplitude * Math.cos(frequency * (offset + delay));
      const sine = amplitude * Math.sin(frequency * (offset + delay));
      returnedRe += reflectedRe * cosine + reflectedIm * sine;
      returnedIm += reflectedIm * cosine - reflectedRe * sine;
    }
    return [reference ** 2, (returnedRe ** 2 + returnedIm ** 2) / packet.exterior_probability];
  });
  const maximum = Math.max(...points.flat());
  return points.map(([reference, returned]) => [reference / maximum, returned / maximum]);
}
