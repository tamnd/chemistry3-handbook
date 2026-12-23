/* Q1, chapter 1: size and energy of an atom with two partners, on two logarithmic axes. The line has all ions with one electron. */
chbFigure("scale-any-atom", (function () {
  var W = 420, H = 240, A0 = 52.91772, RY = 13.605693, MUON = 206.768, U = 1822.888, BLUE = "#1D4ED8", GREY = "#6B7280";
  var MASS = [0, 1.007276, 4, 7, 9, 11, 12, 14, 16, 19, 20, 23, 24, 27, 28, 31, 32, 35, 40, 39, 40];                 // u, the common isotopes
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + ink("fill", hex) + '/>'; }
  function curve(f, a, b, X, Y, hex, w, dash) {               // a line through 121 points of f
    var p = [], i, x;
    for (i = 0; i <= 120; i += 1) { x = a + (b - a) * i / 120; p.push(X(x).toFixed(1) + "," + Y(f(x)).toFixed(1)); }
    return '<polyline fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + ' points="' + p.join(" ") + '"/>';
  }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function X(r) { return 60 + 340 * (lg(r) + 2.2) / 4.5; }
  function Y(e) { return 200 - 166 * lg(e) / 6.3; }
  function rd(x, d) { var k = Math.pow(10, d); return Math.round(x * k) / k + 0; }   // the digits that the readout shows
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.light === 1 ? 1 : MUON, b = v.heavy === 1 ? 1 : MASS[v.z] * U, mu = a * b / (a + b);
      return { mu: rd(mu, 2), size: rd(A0 / v.z / mu, 3), hold: rd(RY * v.z * v.z * mu, 1),
        say: v.heavy === 1 ? (v.z > 1 ? "none" : a === 1 ? "positronium" : "light") : a > 1 ? "muon" : v.z === 1 ? "hydrogen" : "ion" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0.01, 0.1, 1, 10, 100].forEach(function (r) { out.push(line("grid", X(r), Y(1), X(r), 30), text("num", X(r), 215, t.num(r, r < 0.1 ? 2 : r < 1 ? 1 : 0))); });
      [1, 10, 100, 1000, 10000, 100000, 1000000].forEach(function (e, i) {
        if (i) out.push(line("grid", 60, Y(e), 400, Y(e)));
        out.push(text("num", 54, Y(e) + 4, i < 4 ? e : '10<tspan dy="-4" font-size="75%">' + i + "</tspan>", "end"));
      });
      out.push(line("axis", 60, Y(1), 400, Y(1)), line("axis", 60, Y(1), 60, 30));
      out.push('<line x1="' + t.f2(X(A0)) + '" y1="' + t.f2(Y(RY)) + '" x2="' + t.f2(X(A0 / 20)) + '" y2="' + t.f2(Y(400 * RY)) + '" stroke-width="1.6" ' + ink("stroke", GREY) + "/>");
      [[A0, RY, "H", 7, -4], [2 * A0, RY / 2, vi ? "pozitroni" : "positronium", -2, 15], [A0 / 185.84, RY * 185.84, vi ? "proton, muon" : "proton, muon", 7, 13]].forEach(function (p) {
        out.push(dot(X(p[0]), Y(p[1]), 3, GREY), text("lab", X(p[0]) + p[3], Y(p[1]) + p[4], p[2], p[3] < 0 ? "middle" : "start"));
      });
      out.push(dot(X(m.size), Y(m.hold), 6, BLUE));
      out.push(text("lab", 66, 22, vi ? "năng lượng (eV)" : "energy (eV)", "start"), text("lab", 400, 232, vi ? "kích thước (pm)" : "size (pm)", "end"));
      return out.join("");
    },
  };
})());
