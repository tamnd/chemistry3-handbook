/* P5, chapter 1: two levels at the left, and the place of their line on the strip at the right. See figure.yaml. */
chbFigure("p5-line-is-a-difference", (function () {
  var SHAKE = "#C2410C", GREY = "#6B7280", INK = "#111827";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, side, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + side + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function line(x1, y1, x2, y2, hex, width, more) { return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function height(e) { return 222 - 0.046 * e; }
  function place(e) { return 226 + 0.056 * e; }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var gap = v.high - v.low;
      return { line: gap, say: gap !== 2000 ? "moved" : v.low + v.both === 1000 ? "first" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", low = height(v.low + v.both), high = height(v.high + v.both), x = place(m.line), out, k;
      out = '<rect class="bg" x="0" y="0" width="476" height="250"/>' + text(8, 16, vi ? "hai mức" : "two levels", "start") + text(226, 16, vi ? "phổ" : "the spectrum", "start") +
        line(20, low, 130, low, INK, 1.8) + line(20, high, 130, high, INK, 1.8) + text(136, low + 4, t.num(v.low + v.both, 0), "start") + text(136, high + 4, t.num(v.high + v.both, 0), "start") +
        line(75, low, 75, high + 7, SHAKE, 2, 'stroke-dasharray="6 4"') + '<polygon points="75.0,' + f1(high + 1) + " 71.0," + f1(high + 9) + " 79.0," + f1(high + 9) + '" style="' + ink("fill", SHAKE) + '"/>' +
        text(82, (low + high) / 2 + 4, t.num(m.line, 0), "start", SHAKE) +
        '<rect x="226" y="70" width="224" height="90" fill-opacity="0.18" stroke-width="1" style="' + ink("fill", GREY) + ";" + ink("stroke", GREY) + '"/>' + line(x, 70, x, 160, SHAKE, 4) +
        text(x, 62, t.num(m.line, 0), "middle", SHAKE) + line(226, 168, 450, 168, INK, 1);
      for (k = 0; k <= 4; k++) out += line(place(1000 * k), 168, place(1000 * k), 173, INK, 1) + text(place(1000 * k), 187, t.num(1000 * k, 0), "middle");
      return out + text(450, 208, vi ? "vị trí vạch, cm⁻¹" : "place of the line, cm⁻¹", "end", GREY);
    }
  };
})());
