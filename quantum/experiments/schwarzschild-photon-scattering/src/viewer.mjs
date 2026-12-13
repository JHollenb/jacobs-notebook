import { arrivalSamples, buildModes, count, preparePulse, samplePulse } from './model.mjs';
import { drawArrival, sceneRenderer } from './render.mjs';

const find = id => document.getElementById(id);
const scene = find('scene');
const arrival = find('arrival');
const play = find('play');
const timeline = find('time');
const selector = find('packet');
const jumps = document.querySelectorAll('[data-time]');
const drawScene = sceneRenderer(scene);
const real = new Float64Array(count);
const imaginary = new Float64Array(count);
const start = Number(timeline.min);
const end = Number(timeline.max);
const speed = 20;
const percent = value => `${(100 * value).toFixed(2)}%`;

let time = Number(timeline.value);
let frame = 0;
let previousFrame = null;
let pulse;
let normalization;
let arrivals;

function render() {
  samplePulse(pulse, time, real, imaginary);
  drawScene(real, imaginary, normalization);
  find('scene-stage').textContent = time < -28 ? 'Incoming pulse' : time < 37 ? 'At the curvature barrier' : 'Horizon and return waves';
  const clock = `t/M ${time.toFixed(1).replace('-', '−')}`;
  find('clock').value = clock;
  timeline.setAttribute('aria-valuetext', clock);
  for (const jump of jumps) jump.setAttribute('aria-current', Number(jump.dataset.time) === time);
}

function pause() {
  cancelAnimationFrame(frame);
  frame = 0;
  previousFrame = null;
  play.textContent = 'Play';
}

function advance(now) {
  if (previousFrame !== null) time = Math.min(end, time + speed * (now - previousFrame) / 1000);
  previousFrame = now;
  timeline.value = time;
  render();
  if (time === end) pause();
  else frame = requestAnimationFrame(advance);
}

function seek(value) {
  pause();
  timeline.value = value;
  time = Number(timeline.value);
  render();
}

function showPacket(modes, packet) {
  pulse = preparePulse(modes, packet);
  normalization = pulse.reduce((sum, component) => sum + component.amplitude, 0);
  arrivals = arrivalSamples(pulse, packet, 241);
  find('absorbed').textContent = percent(packet.horizon_probability);
  find('reflected').textContent = percent(packet.exterior_probability);
  find('split-horizon').style.flexBasis = percent(packet.horizon_probability);
  find('split-return').style.flexBasis = percent(packet.exterior_probability);
  find('missed').textContent = percent(1 - packet.conditional_mode_fidelity);
  find('settings').textContent = `ωM ${packet.center_omega_M.toFixed(3)} · bandwidth ${packet.rms_bandwidth_omega_M.toFixed(2)}`;
  drawArrival(arrival, arrivals);
  render();
}

async function initialize() {
  const response = await fetch(new URL('../results/schwarzschild-photon.json', import.meta.url));
  if (!response.ok) throw new Error(`Scattering receipt returned HTTP ${response.status}`);
  const receipt = await response.json();
  const modes = buildModes(receipt);
  showPacket(modes, receipt.packets[Number(selector.value)]);
  find('status').hidden = true;
  for (const control of [selector, timeline, play, ...jumps]) control.disabled = false;

  selector.addEventListener('change', () => showPacket(modes, receipt.packets[Number(selector.value)]));
  timeline.addEventListener('input', () => seek(timeline.value));
  for (const jump of jumps) jump.addEventListener('click', () => seek(jump.dataset.time));
  play.addEventListener('click', () => {
    if (frame) {
      pause();
      return;
    }
    if (time === end) seek(start);
    play.textContent = 'Pause';
    frame = requestAnimationFrame(advance);
  });

  const resize = new ResizeObserver(() => {
    drawScene(real, imaginary, normalization);
    drawArrival(arrival, arrivals);
  });
  resize.observe(scene);
  resize.observe(arrival);
}

initialize().catch(error => {
  find('status').textContent = 'Unable to load the wave. Serve this folder over HTTP and reload.';
  console.error(error);
});
