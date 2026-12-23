/* Q1, chapter 1: a ball in the valley of the sum of two costs, and bars for the price and the pull. */
chbFigure("ball-in-the-cost-valley", (function () {
  var W = 420, H = 240, A = 38099.82, B = 1439.9645, A0 = 2 * A / B, RED = "#BE123C", GREEN = "#0F6868", DARK = "#111827";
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
  function sum(r) { return A / (r * r) - B / r; }
  function X(r) { return 44 + 256 * r / 200; }
  function Y(e) { return 44 - 158 * e / 18; }
  function Z(e) { return 124 - 1.35 * e; }
  function rd(x, d) { var k = Math.pow(10, d); return Math.round(x * k) / k + 0; }   // the digits that the readout shows
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = A / (v.r * v.r), b = -B / v.r;
      return { price: rd(a, 1), pull: rd(b, 1), sum: rd(a + b, 1), up: rd(a + b - sum(A0), 1), say: v.r < 52 ? "inside" : v.r > 54 ? "outside" : "best" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s, n, bar;
      [0, -5, -10, -15].forEach(function (e) { out.push(line(e ? "grid" : "axis", X(0), Y(e), X(200), Y(e)), text("num", X(0) - 6, Y(e) + 4, t.num(e, 0), "end")); });
      [0, 50, 100, 150, 200].forEach(function (x) { out.push(text("num", X(x), 217, x)); });
      out.push(line("axis", X(0), 24, X(0), 202), line("axis", X(0), 202, X(200), 202));
      out.push(curve(sum, 24.6, 200, X, Y, DARK, 2.4));
      s = (sum(v.r + 0.01) - sum(v.r - 0.01)) / 0.02 * -(158 / 18) / (256 / 200);          // the slope on the screen
      n = 7 / Math.sqrt(1 + s * s);
      out.push('<circle cx="' + t.f2(X(v.r) + s * n) + '" cy="' + t.f2(Y(m.sum) - n) + '" r="7" fill="#F59E0B" stroke="#111827" stroke-width="1"/>');
      bar = function (x, e, hex, name) {
        out.push('<rect x="' + x + '" y="' + t.f2(Math.min(Z(0), Z(e))) + '" width="26" height="' + t.f2(Math.max(0.5, Math.abs(Z(e) - Z(0)))) + '" ' + ink("fill", hex) + "/>");
        out.push(text("lab", x + 13, 235, name));
      };
      out.push(line("axis", 322, Z(0), 412, Z(0)));
      bar(326, m.price, RED, vi ? "giá" : "price");
      bar(380, m.pull, GREEN, vi ? "lực hút" : "pull");
      out.push(text("lab", X(45), 18, vi ? "tổng (eV)" : "sum (eV)", "start"), text("lab", X(200), 235, "r (pm)", "end"));
      return out.join("");
    },
  };
})());
