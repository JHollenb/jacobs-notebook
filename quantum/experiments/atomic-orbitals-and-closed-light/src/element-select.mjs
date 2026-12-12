import { elements } from './elements.mjs';

export const parameters = new URLSearchParams(window.location.search);
export const element = document.getElementById('element');
element.replaceChildren(...elements.map(({ z, name, symbol }) => new Option(z + ' · ' + symbol + ' · ' + name, z)));
const linkedElement = Number(parameters.get('element'));
if (Number.isInteger(linkedElement) && linkedElement >= 1 && linkedElement <= elements.length) {
  element.value = linkedElement;
}
