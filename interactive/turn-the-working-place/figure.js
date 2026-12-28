/* B3, chapter 4: the working place of the human DNA polymerase beta, entry 2FMS, in angstroms, from data/B3/copying-machines/extract/pocket.csv. The first axis goes
   from the 3' oxygen (atom 8) to the first phosphorus (atom 52). Groups: 0 end of the strand, 1 new letter, 2 side chains, 3 magnesium.
   The still twin is figs/B3/b3-04-turn-the-working-place.py. */
chbFigure("turn-the-working-place", (function () {
  var S = chbSpace, W = 440, H = 350;
  var INK = { C: "#6B7280", N: "#2563EB", O: "#DC2626", P: "#EA8A1F", M: "#4D9A2A" }, SIZE = { C: 0.36, N: 0.38, O: 0.4, P: 0.52, M: 0.8 };
  var ATOMS = [
    ["P", 0, -1.57, 0.44, 4.87], ["O", 0, -1.56, -1.03, 4.98], ["O", 0, -0.32, 1.21, 5.09], ["O", 0, -2.12, 0.84, 3.43], ["C", 0, -3.19, 0.11, 2.82],
    ["C", 0, -3.42, 0.59, 1.41], ["O", 0, -3.82, 1.98, 1.47], ["C", 0, -2.16, 0.58, 0.54], ["O", 0, -2, -0.74, -0], ["C", 0, -2.45, 1.68, -0.46],
    ["C", 0, -3.34, 2.66, 0.31], ["N", 0, -2.69, 3.91, 0.77], ["C", 0, -2.8, 5.05, -0.04], ["O", 0, -3.36, 4.95, -1.15], ["N", 0, -2.28, 6.21, 0.4],
    ["C", 0, -1.66, 6.27, 1.59], ["N", 0, -1.2, 7.46, 2], ["C", 0, -1.5, 5.12, 2.41], ["C", 0, -2.03, 3.97, 1.96], ["C", 2, 1.31, -7.45, 2.12],
    ["C", 2, 0.35, -6.34, 2.58], ["C", 2, 0.29, -5.17, 1.59], ["O", 2, 1.13, -5.13, 0.66], ["O", 2, -0.6, -4.3, 1.74], ["C", 2, -2.39, -5.81, -3.02],
    ["C", 2, -1.58, -4.55, -3.31], ["C", 2, -0.9, -4.02, -2.06], ["O", 2, -1.62, -3.59, -1.13], ["O", 2, 0.34, -4.04, -2], ["C", 2, -5.86, -4.95, 0.23],
    ["C", 2, -4.95, -3.71, 0.09], ["C", 2, -4.37, -3.26, 1.42], ["O", 2, -5.1, -3.28, 2.44], ["O", 2, -3.18, -2.86, 1.44], ["M", 3, 1.79, -3.82, -0.62],
    ["M", 3, -1.2, -2.69, 0.62], ["O", 1, 0.97, 6.62, 0.21], ["C", 1, 0.7, 5.73, -0.59], ["C", 1, 0.65, 4.33, -0.31], ["C", 1, 0.47, 3.46, -1.31],
    ["N", 1, 0.52, 6.06, -1.92], ["C", 1, 0.33, 5.2, -2.97], ["O", 1, 0.19, 5.6, -4.12], ["N", 1, 0.32, 3.86, -2.63], ["C", 1, 0.18, 2.88, -3.72],
    ["C", 1, 1.54, 2.5, -4.32], ["C", 1, 1.88, 1.24, -3.54], ["O", 1, 2.79, 0.4, -4.25], ["O", 1, -0.39, 1.69, -3.2], ["C", 1, 0.51, 0.58, -3.46],
    ["C", 1, 0.35, -0.5, -2.41], ["O", 1, 0.52, 0.03, -1.09], ["P", 1, 1.4, -0.74, -0], ["O", 1, 0.82, -2.11, -0], ["O", 1, 1.33, 0.06, 1.25],
    ["N", 1, 2.94, -0.78, -0.57], ["P", 1, 3.82, -1.75, -1.55], ["O", 1, 4.5, -0.93, -2.58], ["O", 1, 3.01, -2.92, -1.99], ["O", 1, 4.95, -2.31, -0.71],
    ["P", 1, 4.86, -3.28, 0.45], ["O", 1, 5.6, -4.52, 0.11], ["O", 1, 5.27, -2.51, 1.65], ["O", 1, 3.43, -3.66, 0.64]];
  var BONDS = [
    [0, 1], [0, 2], [0, 3], [3, 4], [4, 5], [5, 6], [5, 7], [6, 10], [7, 8], [7, 9], [9, 10], [10, 11], [11, 12], [11, 18], [12, 13], [12, 14], [14, 15],
    [15, 16], [15, 17], [17, 18], [19, 20], [20, 21], [21, 22], [21, 23], [24, 25], [25, 26], [26, 27], [26, 28], [29, 30], [30, 31], [31, 32], [31, 33],
    [36, 37], [37, 38], [37, 40], [38, 39], [39, 43], [40, 41], [41, 42], [41, 43], [43, 44], [44, 45], [44, 48], [45, 46], [46, 47], [46, 49], [48, 49],
    [49, 50], [50, 51], [51, 52], [52, 53], [52, 54], [52, 55], [55, 56], [56, 57], [56, 58], [56, 59], [59, 60], [60, 61], [60, 62], [60, 63]];
  var IONS = [
    [8, 35], [22, 34], [23, 35], [27, 35], [28, 34], [33, 35], [34, 53], [34, 58], [34, 63], [35, 53]];
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var far = S.place([1, 0, 0], { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, true).z;
      var angle = Math.acos(Math.min(1, Math.abs(far))) * 180 / Math.PI;
      return { angle: angle, say: angle <= 15 ? "line" : v.show === 1 ? "bare" : v.show === 2 ? "none" : angle >= 65 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 278, cy: 175, scale: 18.5 }, all = [];
      var seen = ATOMS.map(function (a) { return v.show === 0 || a[1] < 2 || (v.show === 1 && a[1] === 3); });
      var at = ATOMS.map(function (a) { return S.place([a[2], a[3], a[4]], o, true); });
      function stick(b, ink, wide, dash) {
        var p = at[b[0]], q = at[b[1]], d = '" x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '"/>';
        if (seen[b[0]] && seen[b[1]]) all.push({ z: (p.z + q.z) / 2, svg: (dash ? "" : '<line stroke="#1F2937" stroke-width="' + (wide + 1.6) + d) + '<line stroke="' + ink + '" stroke-width="' + wide + (dash ? '" stroke-dasharray="4 3' : "") + d });
      }
      BONDS.forEach(function (b) { stick(b, "#9CA3AF", 3.4); });
      IONS.forEach(function (b) { stick(b, "#4D9A2A", 1.6, true); });
      stick([8, 52], "#E11D48", 2.4, true);
      ATOMS.forEach(function (a, i) {
        if (seen[i]) all.push({ z: at[i].z + 0.3, svg: '<circle cx="' + f2(at[i].x) + '" cy="' + f2(at[i].y) + '" r="' + f2(o.scale * SIZE[a[0]]) + '" fill="' + INK[a[0]] + '" stroke="#1F2937" stroke-width="0.8"/>' });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [["C", "carbon"], ["N", "nitrogen"], ["O", "oxygen"], ["P", "phosphorus"], ["M", "magnesium"]].forEach(function (e, k) {
        out += '<circle cx="18" cy="' + (22 + 22 * k) + '" r="7" fill="' + INK[e[0]] + '" stroke="#1F2937" stroke-width="0.8"/><text class="lab" x="32" y="' + (26 + 22 * k) + '">' + e[1] + "</text>";
      });
      out += '<line x1="9" y1="132" x2="28" y2="132" stroke="#E11D48" stroke-width="2.4" stroke-dasharray="4 3"/><text class="lab" x="34" y="136">3.4 Å</text>';
      return decimals(out + '<line class="axis" x1="12" y1="322" x2="' + f2(12 + 5 * o.scale) + '" y2="322"/><text class="lab" x="12" y="340">5 Å</text>', t);
    },
  };
})());
