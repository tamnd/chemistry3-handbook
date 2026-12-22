/* P1, chapter 1: a thousand walkers with a coin. The heap is the exact share for each place after n throws (Pascal's triangle), so the
   bars have no scatter. A place is n minus an even number. */
chbFigure("heap-of-walkers", (function () {
  var W = 400, H = 190, BASE = 150, U = 7.2;
  function shares(n) {
    var row = [1], k, next;
    for (k = 0; k < n; k++) {
      next = [];
      for (var i = 0; i <= row.length; i++) next.push(((row[i] || 0) + (i ? row[i - 1] : 0)) / 2);
      row = next;
    }
    return row;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var row = shares(v.n), typical = Math.sqrt(v.n), square = 0, inside = 0;
      row.forEach(function (s, i) {
        var x = v.n - 2 * i;
        square += s * x * x;
        if (Math.abs(x) <= typical + 1e-9) inside += s;
      });
      return { square: square, typical: Math.sqrt(square), inside: 100 * inside, say: v.n < 16 ? "narrow" : v.n < 64 ? "wide" : "end" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', row = shares(v.n), top = Math.max.apply(null, row), scale = 105 / Math.max(top, 0.2);
      row.forEach(function (s, i) {
        var x = 200 + U * (v.n - 2 * i);
        if (x > 5 && x < 395 && s > 1e-5) out += '<rect class="ground" x="' + t.f2(x - 0.8 * U) + '" y="' + t.f2(BASE - s * scale) + '" width="' + t.f2(1.6 * U) + '" height="' + t.f2(s * scale) + '"/>';
      });
      out += '<line class="axis" x1="5" x2="395" y1="' + BASE + '" y2="' + BASE + '"/>';
      for (var p = -20; p <= 20; p += 10) {
        out += '<line class="tick" x1="' + (200 + U * p) + '" x2="' + (200 + U * p) + '" y1="' + BASE + '" y2="' + (BASE + 4) + '"/>';
        out += '<text class="num" x="' + (200 + U * p) + '" y="' + (BASE + 32) + '" text-anchor="middle">' + (p < 0 ? "−" + -p : p) + "</text>";
      }
      out += '<line class="force" x1="' + t.f2(200 - U * m.typical) + '" x2="' + t.f2(200 + U * m.typical) + '" y1="' + (BASE + 11) + '" y2="' + (BASE + 11) + '"/>';
      return out + '<text class="lab" x="8" y="18">' + (t.lang === "vi" ? "sau " + v.n + " lần tung" : "after " + v.n + (v.n === 1 ? " throw" : " throws")) + "</text>";
    },
  };
})());
