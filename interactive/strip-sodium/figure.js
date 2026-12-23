/* S13, chapter 6: sodium loses its electrons one after another, with the measured price of each; see figure.yaml. The still
   picture is figs/S13/s13-06-peel-sodium.py. */
chbFigure("strip-sodium", (function () {
  var W = 400, H = 226, PLUS = "#BE123C", MINUS = "#1D4ED8", CX = 82, CY = 100, R = [26, 47, 68], X0 = 186, STEP = 19, Y0 = 180, S = 45;
  var PRICE = [5.1391, 47.2864, 71.62, 98.936, 138.404, 172.23, 208.504, 264.192, 299.856, 1465.0992, 1648.7023];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function shells(n) { var left = 11 - n; return left > 10 ? [2, 8, 1] : left > 2 ? [2, left - 2] : left > 0 ? [left] : []; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var paid = 0, i, n = v.n, q = n > 1 ? PRICE[n - 1] / PRICE[n - 2] : 0;
      for (i = 0; i < n; i++) paid += PRICE[i];
      return { price: n ? PRICE[n - 1] : 0, paid: paid, times: Math.round(q),
        say: !n ? "none" : n === 1 ? "first" : n === 11 ? "bare" : q > 3 ? "leap" : "climb" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s = shells(v.n), i, k, a, x, h;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < s.length; i++) {
        out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + R[i] + '" fill="none" stroke-width="0.8" stroke-dasharray="4 3" ' + ink("stroke", "#6B7280") + "/>");
        for (k = 0; k < s[i]; k++) {
          a = -Math.PI / 2 + (2 * Math.PI * k) / s[i];
          out.push('<circle cx="' + t.f2(CX + R[i] * Math.cos(a)) + '" cy="' + t.f2(CY + R[i] * Math.sin(a)) + '" r="5" fill="' + MINUS + '"/><path d="M' +
            t.f2(CX + R[i] * Math.cos(a) - 2.8) + " " + t.f2(CY + R[i] * Math.sin(a)) + 'h5.6" stroke="#fff" stroke-width="1.4"/>');
        }
      }
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="14" fill="' + PLUS + '"/><text x="' + CX + '" y="' + (CY + 4) + '" text-anchor="middle" font-size="11" fill="#fff">11+</text>');
      out.push(text("lab", CX, 196, "Na" + (v.n ? '<tspan dy="-5" font-size="10">' + (v.n > 1 ? v.n : "") + "+</tspan>" : "") + (s.length ? '<tspan dy="' + (v.n ? 5 : 0) + '">: ' + s.join(", ") + "</tspan>" : "")));
      out.push(text("num", CX + 7, 214, vi ? "số đếm, không phải đường đi" : "a count, not a path"));
      for (i = 0; i <= 3; i++) {
        out.push('<path d="M' + (X0 - 4) + " " + (Y0 - i * S) + "H" + (X0 + 11 * STEP) + '" fill="none" stroke-width="0.5" ' + ink("stroke", "#9CA3AF") + "/>");
        out.push('<text class="num" x="' + (X0 - 7) + '" y="' + (Y0 - i * S + 4) + '" text-anchor="end">' + Math.pow(10, i) + "</text>");
      }
      for (i = 0; i < 11; i++) {
        x = X0 + STEP * i;
        if (i < v.n) {
          h = S * Math.log(PRICE[i]) / Math.LN10;
          out.push('<rect x="' + (x + 2) + '" y="' + t.f2(Y0 - h) + '" width="14" height="' + t.f2(h) + '" fill-opacity="' + (i === v.n - 1 ? 1 : 0.5) + '" ' + ink("fill", MINUS) + "/>");
        }
        out.push(text("num", x + 9, Y0 + 14, i + 1));
      }
      out.push('<text class="num" x="' + (X0 - 26) + '" y="20">' + (vi ? "Giá (eV), thang chia theo mười lần" : "Price (eV), on a scale of tens") + "</text>");
      out.push(text("num", X0 + 5.5 * STEP, Y0 + 32, vi ? "electron thứ mấy" : "which electron"));
      return out.join("");
    },
  };
})());
