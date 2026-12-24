/* P2, chapter 9: strong acid goes into 100 mL of an ethanoate buffer, and the pH comes from the balance of the charges.
   The bars show the millimoles of the two partners. The colours are those of the chapter (figs/P2/_p2_09.py). */
chbFigure("buffer-duel-curves", (function () {
  var W = 400, H = 232, KA = Math.pow(10, -4.76), KW = 1e-14, ACID = "#8A929C", BASE = "#2F5D9B";
  var X0 = 34, X1 = 268, Y0 = 194, Y1 = 26, END = 16, TOP = 24;

  // The charges: h + (sodium less strong acid) = KW/h + base partner. The left side less the right side falls with the pH.
  function ph(acid, base, n) {
    var lo = 0, hi = 14, vol = 100 + n, x, h, k;
    for (k = 0; k < 60; k++) {
      x = (lo + hi) / 2;
      h = Math.pow(10, -x);
      if (h + (base - n) / vol - KW / h - (acid + base) / vol * KA / (KA + h) > 0) lo = x; else hi = x;
    }
    return (lo + hi) / 2;
  }
  function X(n) { return X0 + (X1 - X0) * n / END; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 8; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x, y, u, w) {
    return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>';
  }
  function curve(c, f) {
    for (var pts = [], n = 0; n <= END + 1e-9; n += 0.1) pts.push(X(n).toFixed(2) + "," + Y(f(n)).toFixed(2));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = ph(v.acid, v.base, v.n), left = (v.acid + v.base) * KA / (KA + Math.pow(10, -p));
      return { ph: p, water: ph(0, 0, v.n), left: left, other: v.acid + v.base - left,
        say: v.base === 0 ? "nobody" : v.n === 0 ? "start" : v.n >= v.base ? "broken" : v.n > 0.8 * v.base ? "near" : "holds" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [2, 4, 6, 8].forEach(function (p) { out.push(line("grid", X0, Y(p), X1, Y(p)), text("num", X0 - 5, Y(p) + 3.5, p, "end")); });
      out.push(text("num", X0 - 5, Y0 + 3.5, 0, "end"));
      [0, 4, 8, 12, 16].forEach(function (n) { out.push(text("num", X(n), Y0 + 14, n)); });
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      out.push(text("lab", X0 + 6, Y1 - 10, "pH", "start"));
      out.push(text("lab", X1, Y0 + 30, vi ? "acid mạnh thêm vào, mmol" : "strong acid added, mmol", "end"));
      if (v.base > 0) out.push(line("ref", X(v.base), Y0, X(v.base), Y(8)));
      out.push(curve("alt", function (n) { return ph(0, 0, n); }), curve("path", function (n) { return ph(v.acid, v.base, n); }));
      out.push('<circle class="muted" r="4" cx="' + t.f2(X(v.n)) + '" cy="' + t.f2(Y(m.water)) + '"/>');
      out.push('<circle class="dot" r="4.4" cx="' + t.f2(X(v.n)) + '" cy="' + t.f2(Y(m.ph)) + '"/>');
      out.push(text("num", X(15.9), Y(ph(0, 0, 14)) + 14, vi ? "nước" : "water", "end"));
      // the two partners as bars
      [[300, m.other, ACID, "HA"], [348, m.left, BASE, "A⁻"]].forEach(function (b) {
        var high = (Y0 - Y1) * b[1] / TOP;
        out.push('<rect x="' + b[0] + '" y="' + t.f2(Y0 - high) + '" width="30" height="' + t.f2(high) + '" fill="' + b[2] + '" style="fill:color-mix(in srgb, ' + b[2] + ' 80%, var(--ink, #1a1a1a))"/>');
        out.push(text("num", b[0] + 15, t.f2(Y0 - high - 5), t.num(b[1], 1)), text("lab", b[0] + 15, Y0 + 14, b[3]));
      });
      out.push(line("axis", 292, Y0, 386, Y0), text("lab", 339, Y0 + 30, "mmol"));
      return out.join("");
    },
  };
})());
