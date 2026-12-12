export function mountPreprintPanels() {
  document.getElementById("preprint-field").innerHTML = `
<h2 id="field-heading">Scalar field on the punctured square</h2>
<div class="controls portrait-controls">
  <label>Height
    <select id="height">
      <option value="signed">Signed field</option>
      <option value="absolute">Field magnitude</option>
    </select>
  </label>
  <label>Color
    <select id="color">
      <option value="thermal">Wavelength</option>
      <option value="signed">Field sign</option>
    </select>
  </label>
</div>
<canvas id="portrait" role="img" aria-label="Rotatable 3D height plot of the preprint’s scalar Number field"></canvas>
<label class="rotate">Rotate surface <input id="portrait-angle" type="range" min="-180" max="180" value="31"></label>
<div id="thermal-key" class="legend">
  <span class="wavelength-key"></span><span>380–700 nm</span><span><i class="dot core"></i>Above 700 nm</span>
</div>
<div id="signed-key" class="legend" hidden>
  <span><i class="dot density"></i>Positive</span><span><i class="dot electric"></i>Negative</span>
</div>
<p id="field-read" class="readout" aria-live="polite"></p>
  `;
  document.getElementById("preprint-address").innerHTML = `
<h2 id="address-heading">Zeta–Maxwell address</h2>
<div class="controls address-controls">
  <label>Zeta zero
    <select id="zero"></select>
  </label>
  <label>Branch
    <select id="sign">
      <option value="1">Upper · +γ</option>
      <option value="-1">Lower · −γ</option>
    </select>
  </label>
</div>
<dl class="address-data" aria-live="polite">
  <div><dt>Phase σγ/N</dt><dd id="address-phase"></dd></div>
  <div><dt>Assigned Maxwell energy</dt><dd id="energy"></dd></div>
  <div><dt>Electric field amplitude</dt><dd id="amplitude"></dd></div>
  <div><dt>Round metric radius</dt><dd id="radius"></dd></div>
</dl>
<a id="inspect" href="index.html#cell-heading">Inspect this polarization on the quotient</a>
<p class="readout address-note">The address sets the Maxwell phase on the round quotient. The Number field is plotted on a square.</p>
  `;
  document.getElementById("preprint-scope").innerHTML = `
<summary>Source and display choices</summary>
<p>The scalar field, thermal map, Maxwell energy, and zeta phase follow the preprint. The height surface, sampling grid, and approximate display colors are this reconstruction’s choices. The preprint and the posted hydrogen montage give no reproducible 3D camera or volume-rendering recipe.</p>
<p><a href="https://zenodo.org/records/24616012">Anonymous preprint, pp. 17–20 and 25</a> · <a href="https://x.com/WhatMathMeans/status/2131797854528188898">Hydrogen montage</a></p>
  `;
}
