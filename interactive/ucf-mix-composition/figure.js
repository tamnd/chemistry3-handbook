/* T1, chapter 2: atoms of helium and neon in a box, counted and weighed; see figure.yaml. */
chbFigure("ucf-mix-composition", (function () {
  var W = 460, H = 230, HE = 4.0026, NE = 20.18, GREY = "#6B7280", BLUE = "#1F6FB8";
  /* Thirty places in a grid of six by five, each a little off its middle, in an order from the line s -> 16807 s mod 2147483647 that starts at 7. */
  var AT = (function () {
    var s = 7, p = [];
    function next() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var i = 0; i < 6; i++) for (var j = 0; j < 5; j++) p.push([24 + 31 * i + 5 * (next() - 0.5), 34 + 36 * j + 8 * (next() - 0.5)]);
    for (var k = p.length - 1; k > 0; k--) { var m = Math.floor(next() * (k + 1)), q = p[k]; p[k] = p[m]; p[m] = q; }
    return p;
  })();
  function atom(p, r, fill, name) {
    return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" fill="' + fill + '" fill-opacity="0.3" stroke="' + fill + '" stroke-width="1.3"/><text class="num" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 3.5).toFixed(1) + '" text-anchor="middle">' + name + "</text>";
  }
  function bar(y, share, title) {
    var x = 222, w = 226, a = w * (1 - share / 100);
    return '<text class="lab" x="' + x + '" y="' + (y - 8) + '">' + title + '</text><rect x="' + x + '" y="' + y + '" width="' + a.toFixed(1) + '" height="28" fill="' + GREY + '" fill-opacity="0.35"/><rect x="' + (x + a).toFixed(1) + '" y="' + y + '" width="' + (w - a).toFixed(1) + '" height="28" fill="' + BLUE + '" fill-opacity="0.45"/><rect class="axis" x="' + x + '" y="' + y + '" width="' + w + '" height="28"/>'
      + (a > 24 ? '<text class="num" x="' + (x + a / 2).toFixed(1) + '" y="' + (y + 18) + '" text-anchor="middle">He</text>' : "") + (w - a > 24 ? '<text class="num" x="' + (x + a + (w - a) / 2).toFixed(1) + '" y="' + (y + 18) + '" text-anchor="middle">Ne</text>' : "");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.he + v.ne, g = v.he * HE + v.ne * NE, a = 100 * v.ne / n, w = 100 * v.ne * NE / g;
      return { atoms: a, mass: w, mean: g / n, say: v.ne === 0 ? "none" : w < 50 ? "light" : a <= 50 ? "few" : "heavy" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><rect class="axis" x="6" y="14" width="194" height="186"/>';
      for (var k = 0; k < v.he; k++) out += atom(AT[k], 10, GREY, "He");
      for (k = 0; k < v.ne; k++) out += atom(AT[29 - k], 14, BLUE, "Ne");
      out += bar(56, m.atoms, vi ? "đếm: phần số nguyên tử" : "counted: shares of the atoms") + bar(138, m.mass, vi ? "cân: phần khối lượng" : "weighed: shares of the mass");
      return out + '<text class="num" x="103" y="218" text-anchor="middle">' + (vi ? "không theo tỉ lệ" : "not to scale") + "</text>";
    },
  };
})());
