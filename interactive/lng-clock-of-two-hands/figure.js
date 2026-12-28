/* E4, Chapter 13: a clock with the hand of people and the hand of the rocks. See figure.yaml. */
chbFigure("lng-clock-of-two-hands", (function () {
  var FAST = 70, SLOW = 100000, X = 150, Y = 172, R = 118;
  var GREY = "#6B7280", RED = "#BE123C", TEAL = "#0F766E";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink,#1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function end(turns, len) { var a = 2 * Math.PI * (turns % 1); return [X + len * Math.sin(a), Y - len * Math.cos(a)]; }
  return {
    view: "0 0 476 330",
    model: function (v) {
      var y = Math.pow(10, v.power);
      return { years: y, fast: y / FAST, slow: y / SLOW, say: v.power <= 2 ? "a-life" : v.power <= 3.5 ? "stands-still" : v.power < 5 ? "it-moves" : "full-round" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="330"/>', k, a, b, f = end(m.fast, 98), s = end(m.slow, 70), dash = m.fast > 100;
      out += '<circle cx="' + X + '" cy="' + Y + '" r="' + R + '" fill="none" stroke="' + GREY + '" stroke-width="2.5"/>';
      for (k = 0; k < 60; k++) { a = end(k / 60, R - (k % 5 ? 6 : 13)); b = end(k / 60, R - 2); out += '<path d="M' + f1(a[0]) + " " + f1(a[1]) + "L" + f1(b[0]) + " " + f1(b[1]) + '" stroke="' + GREY + '" stroke-width="' + (k % 5 ? 1 : 2) + '"/>'; }
      if (dash) out += '<circle cx="' + X + '" cy="' + Y + '" r="98" stroke="none" fill-opacity="0.16" style="' + ink("fill", RED) + '"/>';
      out += '<path d="M' + X + " " + Y + "L" + f1(f[0]) + " " + f1(f[1]) + '" stroke-width="3.5" style="' + ink("stroke", RED) + '"/>';
      out += '<path d="M' + X + " " + Y + "L" + f1(s[0]) + " " + f1(s[1]) + '" stroke-width="7" style="' + ink("stroke", TEAL) + '"/><circle cx="' + X + '" cy="' + Y + '" r="8" fill="' + GREY + '"/>';
      out += text(X, 32, t.num(m.years, 0) + (vi ? " năm" : " years"), 'text-anchor="middle"');
      out += '<rect x="296" y="96" width="14" height="14" style="' + ink("fill", RED) + '"/>' + text(318, 108, vi ? "kim con người" : "people") + text(296, 132, vi ? "70 năm một vòng" : "70 years a round");
      out += '<rect x="296" y="180" width="14" height="14" style="' + ink("fill", TEAL) + '"/>' + text(318, 192, vi ? "kim của đá" : "rocks") + text(296, 216, vi ? "100 000 năm một vòng" : "100,000 years a round");
      return out;
    }
  };
})());
