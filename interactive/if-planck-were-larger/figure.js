/* Q1, chapter 1: hydrogen with another constant of Planck or another mass of the electron. Our atom stays as a dashed circle. */
chbFigure("if-planck-were-larger", (function () {
  var W = 420, H = 240, A = 38099.82, B = 1439.9645, A0 = 2 * A / B, BLUE = "#1D4ED8", GREY = "#6B7280";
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
  function X(r) { return 240 + 165 * r / 300; }
  function Y(e) { return 70 - 36 * e / 10; }
  function low(k) { return -B * B / (4 * A * k); }
  function valley(k, hex, dash, w) {
    var f = function (r) { return k * A / (r * r) - B / r; }, top = 9, a = (-B + Math.sqrt(B * B + 4 * k * A * top)) / (2 * top), at = k * A0, bottom = -38, b = 300;
    if (low(k) < bottom) {                                       // a deep valley leaves the graph at the bottom: two pieces
      var d = Math.sqrt(B * B + 4 * k * A * bottom), r1 = (B - d) / (-2 * bottom), r2 = (B + d) / (-2 * bottom);
      return curve(f, a, r1, X, Y, hex, w, dash) + curve(f, r2, b, X, Y, hex, w, dash);
    }
    return curve(f, a, at, X, Y, hex, w, dash) + curve(f, at, b, X, Y, hex, w, dash) + dot(X(at), Y(low(k)), 4, hex);
  }
  function rd(x, d) { var k = Math.pow(10, d); return Math.round(x * k) / k + 0; }   // the digits that the readout shows
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.h * v.h / v.m;
      return { size: rd(k * A0, 1), hold: rd(-low(k), 1), say: Math.abs(k - 1) < 0.01 ? "ours" : k > 1 ? "large" : "small" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k = v.h * v.h / v.m, s = 0.36;
      out.push('<circle cx="103" cy="118" r="' + t.f2(s * Math.min(m.size, 275)) + '" fill="#1D4ED8" fill-opacity="0.12" stroke-width="2" ' + 'stroke="#1D4ED8"/>');
      out.push('<circle cx="103" cy="118" r="' + t.f2(s * A0) + '" fill="none" stroke-dasharray="4 3" stroke-width="1.4" ' + ink("stroke", GREY) + "/>");
      out.push(dot(103, 118, 2.5, "#111827"), text("lab", 103, 234, vi ? "nét đứt: nguyên tử của ta" : "dashed: our atom"));
      [0, -10, -20, -30].forEach(function (e) { out.push(line(e ? "grid" : "axis", X(0), Y(e), X(300), Y(e)), text("num", X(0) - 6, Y(e) + 4, t.num(e, 0), "end")); });
      [0, 100, 200, 300].forEach(function (x) { out.push(text("num", X(x), 221, x)); });
      out.push(line("axis", X(0), 34, X(0), 207), line("axis", X(0), 207, X(300), 207));
      out.push(valley(1, GREY, "4 3", 1.4), valley(k, BLUE, "", 2.4));
      out.push(text("lab", X(0) + 6, 24, vi ? "tổng (eV)" : "sum (eV)", "start"), text("lab", X(300), 236, "r (pm)", "end"));
      return out.join("");
    },
  };
})());
