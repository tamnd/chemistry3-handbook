/* P5, chapter 5: two ladders of turning levels of HCl, B x - D x^2 with x = J(J + 1), and the lines between them, one more for each step of the slider: R(0), P(1), R(1), P(2) and so on.
   The height of a line is the crowd of its lower level at 298 K times the share of the directions times its place, as `band` in figs/P5/_p5_numbers.py. */
chbFigure("build-the-band", (function () {
  var W = 420, H = 312, X0 = 44, X1 = 384, LOW = 196, UP = 100, K = 0.82, Z0 = 278, ZH = 56, A = 2670, Z = 3065, BLUE = "#1D4ED8", BROWN = "#9A3412";
  var O = 2885.98, B0 = 10.4405, B1 = 10.1371, D = 5.272e-4, HEAT = 0.695034800 * 298;

  function level(b, j) { var x = j * (j + 1); return b * x - D * x * x; }
  function one(n) {
    var r = n % 2 === 1, j = r ? (n - 1) / 2 : n / 2, up = r ? j + 1 : j - 1, place = O + level(B1, up) - level(B0, j);
    return { r: r, j: j, up: up, place: place, high: (r ? j + 1 : j) * Math.exp(-level(B0, j) / HEAT) * place };
  }
  var most = 0, i;
  for (i = 1; i <= 18; i++) most = Math.max(most, one(i).high);
  function X(p) { return X0 + (X1 - X0) * (p - A) / (Z - A); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = one(v.n);
      return { from: a.j, to: a.up, place: a.place, high: a.high / most, say: v.n === 1 ? "first" : v.n < 5 ? "hole" : v.n < 11 ? "comb" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, n, a, x, y0, y1, last, colour, dash, name, p;
      for (j = 0; j <= 9; j++) {
        out.push('<path stroke="#374151" stroke-width="1.5" d="M' + X0 + " " + t.f2(LOW - K * j * (j + 1)) + "H" + X1 + '"/>', '<path stroke="#C2410C" stroke-width="1.5" d="M' + X0 + " " + t.f2(UP - K * j * (j + 1)) + "H" + X1 + '"/>');
        if (j === 0 || j > 3) out.push(text("num", X1 + 5, LOW - K * j * (j + 1) + 3.5, String(j), "start"), text("num", X1 + 5, UP - K * j * (j + 1) + 3.5, String(j), "start"));
      }
      out.push(text("lab", X0 - 6, UP - 30, '<tspan font-style="italic">v</tspan> = 1', "end"), text("lab", X0 - 6, LOW - 30, '<tspan font-style="italic">v</tspan> = 0', "end"), text("lab", X1 + 5, 16, '<tspan font-style="italic">J</tspan>', "start"));
      out.push('<path class="axis" d="M' + X0 + " " + Z0 + "H" + X1 + '"/>');
      for (p = 2700; p <= 3050; p += 50) out.push('<path class="tick" d="M' + t.f2(X(p)) + " " + Z0 + 'v4"/>', text("num", X(p), Z0 + 15, String(p)));
      for (n = 1; n <= v.n; n++) {
        a = one(n); x = X(a.place); last = n === v.n; colour = a.r ? BLUE : BROWN; dash = a.r ? "" : ' stroke-dasharray="4 2.5"';
        y0 = LOW - K * a.j * (a.j + 1); y1 = UP - K * a.up * (a.up + 1);
        out.push('<path fill="none" stroke="' + colour + '" stroke-width="' + (last ? 2.8 : 1.3) + '"' + dash + ' d="M' + t.f2(x) + " " + t.f2(y0) + "V" + t.f2(y1 + 6) + '"/>');
        out.push('<path fill="' + colour + '" d="M' + t.f2(x) + " " + t.f2(y1) + 'l-3.4 7.5h6.8z"/>');
        out.push('<path fill="none" stroke="' + colour + '" stroke-width="' + (last ? 4 : 2.4) + '"' + (a.r ? "" : ' stroke-dasharray="3 1.6"') + ' d="M' + t.f2(x) + " " + Z0 + "v" + t.f2(-ZH * a.high / most) + '"/>');
        if (last) {
          name = (a.r ? "R(" : "P(") + a.j + ")";
          out.push('<path stroke="' + colour + '" stroke-width="0.8" stroke-dasharray="1.5 3" d="M' + t.f2(x) + " " + t.f2(y0) + "V" + t.f2(Z0 - ZH * a.high / most) + '"/>');
          out.push(text("lab", x + (a.r ? 6 : -6), Z0 - ZH * a.high / most + 3, name, a.r ? "start" : "end", ' style="font-size:15px;fill:' + colour + '"'));
        }
      }
      out.push(text("lab", X1, Z0 + 31, vi ? "vị trí, cm⁻¹" : "place, cm⁻¹", "end"));
      out.push(text("lab", 8, Z0 + 31, vi ? "khoảng cách hai thang vẽ quá nhỏ" : "gap between the ladders drawn too small", "start"));
      return out.join("");
    },
  };
})());
