/* P2, chapter 9: the buffer capacity of one weak acid and its partner against the pH, with the two walls of water. */
chbFigure("capacity-curve", (function () {
  var W = 400, H = 232, KW = 1e-14, X0 = 44, X1 = 384, Y0 = 194, Y1 = 28, TOP = 0.2;

  function pair(c, pka, p) {
    var k = Math.pow(10, -pka), h = Math.pow(10, -p);
    return Math.LN10 * c * k * h / ((k + h) * (k + h));
  }
  function water(p) { return Math.LN10 * (Math.pow(10, -p) + KW * Math.pow(10, p)); }
  function X(p) { return X0 + (X1 - X0) * (p - 1) / 12; }
  function Y(b) { return Y0 - (Y0 - Y1) * b / TOP; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x, y, u, w) {
    return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>';
  }
  function curve(c, f) {
    for (var pts = [], p = 1, k = 0; k <= 480; k++) {
      p = 1 + k / 40;
      if (f(p) <= TOP) pts.push(X(p).toFixed(2) + "," + Y(f(p)).toFixed(2));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = pair(v.c, v.pka, v.ph), w = water(v.ph), far = Math.abs(v.ph - v.pka);
      return { beta: a + w, best: Math.LN10 / 4 * v.c, share: 100 * 4 * a / (Math.LN10 * v.c),
        base: 100 / (1 + Math.pow(10, v.pka - v.ph)),
        say: w > a && w > 0.005 ? "wall" : far < 0.3 ? "top" : far <= 1 ? "side" : "tail" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y = Math.max(Y1 - 8, Y(m.beta)), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect class="fill-soft" x="' + t.f2(X(v.pka - 1)) + '" y="' + Y1 + '" width="' + t.f2(X(3) - X(1)) + '" height="' + (Y0 - Y1) + '"/>');
      [0.05, 0.1, 0.15, 0.2].forEach(function (b) { out.push(line("grid", X0, Y(b), X1, Y(b)), text("num", X0 - 5, Y(b) + 3.5, t.num(b, 2), "end")); });
      out.push(text("num", X0 - 5, Y0 + 3.5, 0, "end"));
      [1, 3, 5, 7, 9, 11, 13].forEach(function (p) { out.push(text("num", X(p), Y0 + 14, p)); });
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      out.push(text("lab", X0 + 6, Y1 - 18, "β, mol/L", "start"), text("lab", X1, Y0 + 30, "pH", "end"));
      out.push(text("num", t.f2(X(v.pka)), Y1 - 5, vi ? "một đơn vị pH mỗi bên" : "one step to each side"));
      out.push(curve("alt", water), curve("path", function (p) { return pair(v.c, v.pka, p) + water(p); }));
      out.push(line("ref", X(v.ph), Y0, X(v.ph), y));
      out.push(m.beta <= 0.21 ? '<circle class="dot" r="4.4" cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(y) + '"/>'
        : '<path class="fill-ink" d="M' + t.f2(X(v.ph)) + " " + (Y1 - 12) + 'l5 9h-10z"/>');
      return out.join("");
    },
  };
})());
