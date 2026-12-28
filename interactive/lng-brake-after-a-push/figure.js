/* E4, Chapter 13: the store of carbon in air and sea after a push, with a brake of a chosen strength. See figure.yaml. */
chbFigure("lng-brake-after-a-push", (function () {
  var GIVE = 0.0738, STORE = 39120, X0 = 56, X1 = 450, Y0 = 250, Y1 = 40;
  var GREY = "#6B7280", RED = "#BE123C", TEAL = "#0F766E";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink,#1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function rate(c, n) { return GIVE / STORE * (1 - Math.pow(c, n)); }
  function step(c, n, h) {
    var a = rate(c, n), b = rate(c + h / 2 * a, n), d = rate(c + h / 2 * b, n), e = rate(c + h * d, n);
    return c + h / 6 * (a + 2 * b + 2 * d + e);
  }
  function run(c, n, years, steps) { for (var k = 0; k < steps; k++) c = step(c, n, years / steps); return c; }
  return {
    view: "0 0 476 360",
    model: function (v) {
      var c0 = 1 + v.push / 100, c = run(c0, v.strength, 1000 * v.time, 4000), left = v.push ? 100 * (c - 1) / (c0 - 1) : 0;
      var say = !v.push ? "no-push" : !v.strength ? "no-brake" : !v.time ? "start" : left > 50 ? "more-than-half" : left > 5 ? "less-than-half" : "nearly-gone";
      return { store: STORE * c, left: left, stone: GIVE * Math.pow(c, v.strength), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="360"/>', k, c = 1 + v.push / 100, p = [], x, y;
      function px(time) { return X0 + (X1 - X0) * time / 1000; }
      function py(c) { return (Y0 + Y1) / 2 - (c - 1) * 100 * (Y0 - Y1) / 44; }
      out += '<path d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none" stroke="' + GREY + '" stroke-width="1.3"/>';
      for (k = 0; k <= 1000; k += 200) out += '<path d="M' + f1(px(k)) + " " + Y0 + 'v5" stroke="' + GREY + '" stroke-width="1.2"/>' + text(px(k), Y0 + 20, t.num(k, 0), 'text-anchor="middle"');
      for (k = -20; k <= 20; k += 10) out += '<path d="M' + X0 + " " + f1(py(1 + k / 100)) + "H" + X1 + '" stroke="' + GREY + '" stroke-opacity="' + (k ? 0.25 : 0.8) + '" stroke-width="1.1"' + (k ? "" : ' stroke-dasharray="5 4"') + "/>" + text(X0 - 7, py(1 + k / 100) + 5, (k > 0 ? "+" : k < 0 ? "\u2212" : "") + Math.abs(k), 'text-anchor="end"');
      out += text(X0, 24, vi ? "kho không khí và biển, lệch bao nhiêu phần trăm" : "store of air and sea, percent off its old size");
      out += text((X0 + X1) / 2, Y0 + 40, vi ? "nghìn năm sau cú đẩy" : "thousand years after the push", 'text-anchor="middle"');
      out += '<path d="M' + X0 + " " + f1(py(c)) + "H" + X1 + '" stroke="' + GREY + '" stroke-width="1.6" stroke-dasharray="2 4"/>';
      for (k = 0; k <= 100; k++) { p.push(f1(px(10 * k)) + "," + f1(py(c))); c = run(c, v.strength, 10000, 20); }
      out += '<polyline points="' + p.join(" ") + '" fill="none" stroke-width="2.6" style="' + ink("stroke", TEAL) + '"/>';
      x = px(v.time); y = py(m.store / STORE);
      out += '<path d="M' + f1(x) + " " + Y0 + "V" + f1(y) + '" stroke-width="1.3" style="' + ink("stroke", RED) + '"/><circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="6" style="' + ink("fill", RED) + '"/>';
      /* two bars: what volcanoes give and what goes into stone */
      function bar(y, share, hex, words) { return text(X0, y + 13, words) + '<rect x="250" y="' + y + '" width="' + f1(share * 78) + '" height="16" fill-opacity="0.6" style="' + ink("fill", hex) + '"/>'; }
      out += bar(302, 1, RED, vi ? "núi lửa cho ra" : "volcanoes give");
      return out + bar(328, m.stone / GIVE, TEAL, vi ? "đi vào đá" : "goes into stone");
    }
  };
})());
