/* Q1, chapter 1: a round room with one wave in it, and the curve of its price. */
chbFigure("squeeze-the-room", (function () {
  var W = 420, H = 230, A = 38099.82, RED = "#BE123C", BLUE = "#1D4ED8";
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
  function price(r) { return A / (r * r); }
  function X(r) { return 230 + 170 * r / 200; }
  function Y(e) { return 190 - 150 * e / 180; }
  function rd(x, d) { var k = Math.pow(10, d); return Math.round(x * k) / k + 0; }   // the digits that the readout shows
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { wave: rd(2 * Math.PI * v.r, 0), price: rd(price(v.r), 1), say: v.r < 35 ? "small" : v.r <= 110 ? "atom" : "large" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], R = 0.42 * v.r, p = [], k, a, r;
      out.push('<circle cx="100" cy="112" r="' + t.f2(R) + '" fill="none" class="grid" stroke-dasharray="3 4"/>');
      for (k = 0; k <= 120; k += 1) {
        a = 2 * Math.PI * k / 120;
        r = R * (1 + 0.17 * Math.sin(a));
        p.push(t.f2(100 + r * Math.cos(a)) + "," + t.f2(112 - r * Math.sin(a)));
      }
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", BLUE) + ' points="' + p.join(" ") + '"/>');
      out.push(line("axis", 100, 112, 100 + R, 112), dot(100, 112, 2.5, "#111827"), text("lab", 100, 222, "r = " + v.r + " pm"));
      [0, 60, 120, 180].forEach(function (e) { out.push(line("grid", X(0), Y(e), X(200), Y(e)), text("num", X(0) - 6, Y(e) + 4, e, "end")); });
      [0, 50, 100, 150, 200].forEach(function (x) { out.push(text("num", X(x), 206, x)); });
      out.push(curve(price, 14.55, 200, X, Y, RED, 2.2), line("axis", X(0), Y(0), X(200), Y(0)), line("axis", X(0), Y(0), X(0), Y(180)));
      out.push(dot(X(v.r), Y(m.price), 5, RED));
      out.push(text("lab", X(0), 24, vi ? "giá (eV)" : "price (eV)", "start"), text("lab", X(200), 223, vi ? "kích thước (pm)" : "size (pm)", "end"));
      return out.join("");
    },
  };
})());
