/* B2, chapter 5: from glucose to pyruvate, step by step, with the four books beside the molecule; see figure.yaml. */
chbFigure("walk-the-ten-steps", (function () {
  var W = 460, H = 268, RT = 8.314462618 * 310.15 / 1000, DARK = "#1F2937", BLUE = "#1D4ED8", PURPLE = "#86198F", GREEN = "#15803D", GREY = "#6B7280";
  // a row of a chain: number in glucose, left side, right side, bond to the next atom
  function six(top, second, last) { return [[1].concat(top), [2].concat(second), [3, "HO", "H", 1], [4, "H", "OH", 1], [5, "H", "OH", 1], [6, "H\u2082", last, 0]]; }
  function half(a, rows) { return rows.map(function (r, k) { return [a[k]].concat(r); }); }
  var UP = [3, 2, 1], LOW = [4, 5, 6], TIP = ["H\u2082", "P", 0], ACID = ["O=", "O\u207B", 1];
  function twice(rows) { return [half(UP, rows), half(LOW, rows)]; }
  var ALDE = [["H", "=O", 1], ["H", "OH", 1], TIP];
  var FORMS = [
    [six(["H", "=O", 1], ["H", "OH", 1], "OH")], [six(["H", "=O", 1], ["H", "OH", 1], "P")], [six(["H\u2082", "OH", 1], ["", "=O", 1], "P")],
    [six(["H\u2082", "P", 1], ["", "=O", 1], "P")], [half([1, 2, 3], [["H\u2082", "P", 1], ["", "=O", 1], ["H\u2082", "OH", 0]]), half(LOW, ALDE)],
    twice(ALDE), twice([["O=", "P", 1], ["H", "OH", 1], TIP]), twice([ACID, ["H", "OH", 1], TIP]), twice([ACID, ["H", "P", 1], ["H\u2082", "OH", 0]]),
    twice([ACID, ["", "P", 2], ["H\u2082", "", 0]]), twice([ACID, ["", "=O", 1], ["H\u2083", "", 0]])];
  var NAMES = ["glucose", "glucose 6-phosphate", "fructose 6-phosphate", "fructose 1,6-bisphosphate", "", "2 \u00D7 glyceraldehyde 3-phosphate", "2 \u00D7 1,3-bisphosphoglycerate",
    "2 \u00D7 3-phosphoglycerate", "2 \u00D7 2-phosphoglycerate", "2 \u00D7 phosphoenolpyruvate", "2 \u00D7 pyruvate"];
  // standard value, quotient in the red blood cell in mol/L, runs for one glucose
  var T = 1.85e-3, D = 0.14e-3, STEPS = [[-16.7, 0.083 / 5 * D / T, 1], [1.67, 0.014 / 0.083, 1], [-14.2, 0.031 / 0.014 * D / T, 1], [23.9, 0.14e-3 * 0.019 / 0.031, 1], [7.56, 0.019 / 0.14, 1],
    [6.30, 0.001 / 0.019 / 1e-3 / 1000, 2], [-18.9, 0.12 / 0.001 * T / D, 2], [4.4, 0.03 / 0.12, 2], [1.8, 0.023 / 0.03, 2], [-31.7, 0.051 / 0.023 * T / D, 2]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, hex, w) { return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '" ' + ink("stroke", hex) + "/>"; }
  function white(x, y, s) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="7.5" fill="' + PURPLE + '"/><text class="num" style="fill:#fff" x="' + f1(x) + '" y="' + f1(y + 4) + '" text-anchor="middle">' + s + "</text>"; }
  function side(x, y, s, d) {
    if (!s) return "";
    if (s === "=O" || s === "O=") return line(x + d * 9, y - 2, x + d * 17, y - 2, DARK, 1.2) + line(x + d * 9, y + 2, x + d * 17, y + 2, DARK, 1.2) + text(x + d * 23, y + 4, "O");
    if (s === "P") return line(x + d * 9, y, x + d * 15, y, DARK, 1.2) + text(x + d * 21, y + 4, "O") + line(x + d * 27, y, x + d * 31, y, DARK, 1.2) + white(x + d * 38, y, "P");
    return line(x + d * 9, y, x + d * 15, y, s.charAt(0) === "H" && s !== "HO" ? GREY : DARK, 1.2) + text(x + d * 17, y + 4, s, d > 0 ? "start" : "end");
  }
  function chain(x, y, rows, h) {
    var s = "", k, r, v;
    for (k = 0; k < rows.length; k++) {
      r = rows[k]; v = y + k * h;
      if (r[3] === 1) s += line(x, v + 9, x, v + h - 9, DARK, 1.5);
      if (r[3] === 2) s += line(x - 2.5, v + 9, x - 2.5, v + h - 9, DARK, 1.5) + line(x + 2.5, v + 9, x + 2.5, v + h - 9, DARK, 1.5);
      s += side(x, v, r[1], -1) + side(x, v, r[2], 1);
      s += '<circle cx="' + f1(x) + '" cy="' + f1(v) + '" r="9" fill="' + GREY + '" fill-opacity="' + (r[0] > 3 ? 0.22 : 0.02) + '" stroke-width="1.4" ' + ink("stroke", DARK) + "/>" + text(x, v + 4, r[0]);
    }
    return s;
  }
  function tray(x, y, full) {
    var dot = '" r="1.9" fill="' + BLUE + '"/>';
    return '<circle cx="' + x + '" cy="' + y + '" r="8.5" fill="' + BLUE + '" fill-opacity="' + (full ? 0.18 : 0) + '" stroke-width="1.5" ' + ink("stroke", BLUE) + "/>" +
      (full ? '<circle cx="' + (x - 3) + '" cy="' + y + dot + '<circle cx="' + (x + 3) + '" cy="' + y + dot : "");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), g = 0, k;
      for (k = 0; k < n; k++) g += STEPS[k][2] * (STEPS[k][0] + RT * Math.log(STEPS[k][1]));
      return { net: (n > 6 ? 2 : 0) + (n > 9 ? 2 : 0) - (n > 0 ? 1 : 0) - (n > 2 ? 1 : 0), trays: n > 5 ? 2 : 0, chain: [0, 1, 1, 2, 2, 2, 4, 2, 2, 2, 0][n], g: g, say: "after-" + n };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.n), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', form = FORMS[n], k, paid = (n > 0 ? 1 : 0) + (n > 2 ? 1 : 0), made = m.net + paid, x = 232, len;
      if (form.length === 1) out += chain(98, 30, form[0], 34);
      else out += chain(50, 64, form[0], 42) + chain(156, 64, form[1], 42);
      if (n === 4) out += text(50, 178, vi ? "dihydroxyacetone" : "dihydroxyacetone") + text(50, 193, "phosphate") + text(156, 178, "glyceraldehyde") + text(156, 193, "3-phosphate");
      else out += text(98, form.length === 1 ? 232 : 186, NAMES[n]);
      out += text(98, 256, n === 0 ? (vi ? "trước bước 1" : "before step 1") : (vi ? "sau bước " : "after step ") + n);
      out += '<line class="axis" x1="216" y1="14" x2="216" y2="254"/>';
      out += text(x, 28, vi ? "carbon" : "carbon", "start");
      for (k = 0; k < 6; k++) out += '<circle cx="' + f1(x + 90 + 16 * k + (n > 3 && k > 2 ? 14 : 0)) + '" cy="24" r="6" ' + ink("fill", DARK) + "/>";
      out += text(x, 78, vi ? "electron" : "electrons", "start") + tray(x + 92, 74, m.trays > 0) + tray(x + 116, 74, m.trays > 0) + text(x + 132, 78, m.trays ? "2 NADH" : (vi ? "khay trống" : "empty trays"), "start");
      out += text(x, 128, vi ? "phosphate" : "phosphate", "start") + text(x + 86, 128, vi ? "ATP đã trả" : "ATP paid", "start") + text(x + 86, 150, vi ? "ATP tạo ra" : "ATP made", "start");
      for (k = 0; k < paid; k++) out += white(x + 158 + 17 * k, 124, "P");
      for (k = 0; k < made; k++) out += white(x + 158 + 17 * k, 146, "P");
      out += text(x, 200, vi ? "năng lượng Gibbs, kJ/mol" : "Gibbs energy, kJ/mol", "start") + line(x + 170, 210, x + 170, 236, DARK, 1.4);
      len = -m.g * 1.7;
      out += '<rect x="' + f1(x + 170 - len) + '" y="214" width="' + f1(len) + '" height="18" fill="' + GREEN + '" fill-opacity="0.35" stroke-width="1.3" ' + ink("stroke", GREEN) + "/>";
      return out + text(x + 176, 228, t.num(m.g, 0), "start") + text(x + 170, 252, "0");
    },
  };
})());
