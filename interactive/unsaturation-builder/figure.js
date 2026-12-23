/* A2, chapter 1: the places for hydrogen in a formula, and the pairs of places that stay empty. Each pair is a ring or an extra bond.
   The still picture is figs/A2/a2-01-unsaturation-builder.py. */
chbFigure("unsaturation-builder", (function () {
  var W = 420, H = 232, BLUE = "#1D4ED8", GREEN = "#4D7C0F", RED = "#BE123C", LOW = "₀₁₂₃₄₅₆₇₈₉";

  function part(symbol, n) {
    return n ? symbol + (n > 1 ? String(n).split("").map(function (k) { return LOW[+k]; }).join("") : "") : "";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var places = 2 * v.c + 2 + v.n, d = (places - v.h - v.x) / 2;
      return { places: places, d: d, say: d < 0 ? "over" : d % 1 ? "half" : d === 0 ? "full" : "pairs" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", n = Math.max(m.places, v.h + v.x);
      function text(x, y, s, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function at(i) { var k = i % 10; return [31 + 38 * k + 4 * (Math.floor(k / 2) - 2), 76 + 44 * Math.floor(i / 10)]; }
      text(W / 2, 30, part("C", v.c) + part("H", v.h) + part("X", v.x) + part("N", v.n) + part("O", v.o), 20);
      for (var i = v.h + v.x; i + 1 < m.places; i += 2) {
        var a = at(i), b = at(i + 1);
        if (a[1] === b[1]) out.push('<rect class="muted" x="' + t.f2(a[0] - 19) + '" y="' + (a[1] - 19) + '" width="' + t.f2(b[0] - a[0] + 38) + '" height="38" rx="9"/>');
        else out.push('<path class="muted" d="M' + t.f2(a[0] + 19) + " " + (a[1] - 19) + "h-38v38h38M" + t.f2(b[0] - 19) + " " + (b[1] - 19) + 'h38v38h-38"/>');
      }
      for (i = 0; i < n; i++) {
        var p = at(i), full = i < v.h + v.x, over = i >= m.places, ink = !full || over ? RED : i < v.h ? BLUE : GREEN;
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + p[1] + '" r="14" fill="' + (full ? ink : "none") + '" fill-opacity="0.15" stroke="' + ink + '" stroke-width="1.6"' + (full ? "" : ' stroke-dasharray="4 3"') + "/>");
        if (full) text(p[0], p[1] + 5, i < v.h ? "H" : "X", 14, ink);
      }
      text(W / 2, 222, m.d < 0 ? (vi ? "quá nhiều H" : "too many H") + (v.x ? (vi ? " và X" : " and X") : "") : "D = " + (m.places - v.h - v.x) + "/2 = " + (vi ? String(m.d).replace(".", ",") : m.d), 16, m.say === "half" || m.say === "over" ? RED : null);
      return out.join("");
    },
  };
})());
