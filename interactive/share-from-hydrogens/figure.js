/* O1, chapter 12: the shares of the products from the number of the hydrogens of each kind and the rate for each of them.
   The area of a block is its share. The still twin is figs/O1/o1-12-share-from-hydrogens.py. */
chbFigure("share-from-hydrogens", (function () {
  var W = 420, H = 236, BLOCK = ["#1D4ED8", "#0F6868", "#B45309"];
  /* the numbers of the primary, secondary and tertiary hydrogen atoms */
  var M = [{ name: "propane", n: [6, 2, 0] }, { name: "butane", n: [6, 4, 0] }, { name: "2-methylpropane", n: [9, 0, 1] }, { name: "2-methylbutane", n: [9, 2, 1] }];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function shares(v) {
    var s = [1, v.second, v.third], part = M[v.pick - 1].n.map(function (n, i) { return n * s[i]; });
    var sum = part[0] + part[1] + part[2];
    return part.map(function (p) { return 100 * p / sum; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = shares(v), top = Math.max(p[0], p[1], p[2]);
      return { primary: p[0], secondary: p[1], tertiary: p[2], say: top > 95 ? "pure" : p[0] === top ? "many" : "easy" };
    },
    draw: function (v, m, t) {
      var one = M[v.pick - 1], s = [1, v.second, v.third], p = shares(v), vi = t.lang === "vi", x = 52, y0 = 172;
      var all = one.n[0] + one.n[1] + one.n[2], step = 264 / all, gap = 24;
      var high = Math.max.apply(null, s.filter(function (_, i) { return one.n[i]; }).concat([1])), k = 128 / high;
      var words = vi ? ["bậc một", "bậc hai", "bậc ba"] : ["primary", "secondary", "tertiary"];
      function text(px, py, w, extra) { return '<text class="lab" text-anchor="middle" x="' + t.f2(px) + '" y="' + t.f2(py) + '" ' + (extra || "") + ">" + w + "</text>"; }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><path class="axis" d="M40 172V34M36 41L40 34L44 41M40 172H400"/>';
      out += text(40, 22, vi ? "tốc độ cho một hydrogen" : "rate for each hydrogen", "").replace('text-anchor="middle" x="40.00"', 'x="12"');
      out += text(25, y0 - k * high + 4, t.num(high, high < 10 ? 1 : 0));
      one.n.forEach(function (n, i) {
        if (!n) return;
        var w = n * step, h = k * s[i];
        out += '<rect x="' + t.f2(x) + '" y="' + t.f2(y0 - h) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '" fill-opacity="0.45" stroke-width="1.2" ' +
          ink("fill", BLOCK[i]).replace('"', '"') + ' stroke="currentColor"/>';
        for (var j = 1; j < n; j++) out += '<path stroke="currentColor" stroke-width="0.6" opacity="0.5" d="M' + t.f2(x + j * step) + " " + t.f2(y0 - h) + "V" + y0 + '"/>';
        out += text(x + w / 2, y0 - h - 6, t.num(p[i], 0) + " %", ink("fill", BLOCK[i])) + text(x + w / 2, y0 + 16, n + " H") + text(x + w / 2, y0 + 32, words[i], ink("fill", BLOCK[i]));
        x += w + gap + 22;
      });
      return out + text(W / 2, H - 8, one.name);
    },
  };
})());
