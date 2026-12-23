/* O1, chapter 8: the share of the stream with the base for four bromides, on an axis with powers of ten. */
chbFigure("share-slider", (function () {
  var W = 400, H = 262, X0 = 44, X1 = 380, Y0 = 216, Y1 = 34;
  // bromomethane, bromoethane, 2-bromopropane, 2-bromo-2-methylpropane in ethanol with 20 percent water at 55 degrees
  var K = [0.349, 0.139, 0.237, 1010], K2 = [2140, 171, 4.75, 0];

  function share(n, q) { return 100 * K2[n] * q / (K[n] + K2[n] * q); }
  function X(l) { return X0 + (X1 - X0) * (l + 5) / 5; }
  function Y(s) { return Y0 - (Y0 - Y1) * s / 100; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.r - 1, q = Math.pow(10, v.l), s = share(n, q);
      return { q: q, s: s, k: K[n] + K2[n] * q, say: n === 3 ? "none" : s < 10 ? "low" : s <= 90 ? "both" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, i, pts;
      [0, 25, 50, 75, 100].forEach(function (s) {
        out.push('<line class="' + (s ? "grid" : "axis") + '" x1="' + X0 + '" y1="' + Y(s) + '" x2="' + X1 + '" y2="' + Y(s) + '"/>', text("num", X0 - 7, Y(s) + 3.5, s, "end"));
      });
      for (i = -5; i <= 0; i += 1) {
        out.push('<line class="tick" x1="' + X(i) + '" y1="' + Y0 + '" x2="' + X(i) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(i), Y0 + 16, t.num(Math.pow(10, i), -i)));
      }
      for (n = 0; n < 4; n += 1) {
        pts = [];
        for (i = -5; i <= 0.001; i += 0.05) { pts.push(t.f2(X(i)) + "," + t.f2(Y(share(n, Math.pow(10, i))))); }
        out.push('<polyline class="' + (n === v.r - 1 ? "path" : "ref") + '" fill="none" points="' + pts.join(" ") + '"/>');
      }
      out.push(text("lab", X1, Y0 + 32, vi ? "bazơ, mol/L" : "base, mol/L", "end"), text("lab", 8, 18, vi ? "phần của dòng có bazơ, %" : "share of the stream with the base, %", "start"));
      out.push('<circle class="fill-a" cx="' + t.f2(X(v.l)) + '" cy="' + t.f2(Y(m.s)) + '" r="6.5"/>');
      return out.join("");
    },
  };
})());
