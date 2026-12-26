/* A3, chapter 12: one large portion or many small ones; see figure.yaml. On the left 100 dots stand for all of X: the full ones are still in the water. */
chbFigure("portions", (function () {
  var W = 460, H = 235, BLUE = "#1D4ED8", BROWN = "#A16207", X0 = 206, X1 = 446, Y0 = 188, Y1 = 28;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>";
  }
  function left(d, n) { return 100 * Math.pow(50 / (50 + d * 15 / n), n); }
  function X(n) { return X0 + (n - 0.4) / 10 * (X1 - X0); }
  function Y(p) { return Y0 - p / 100 * (Y0 - Y1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { left: left(v.much, v.n), floor: 100 * Math.exp(-0.3 * v.much), say: v.n < 2 ? "one" : v.n < 5 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, full = Math.round(m.left), x, y, p;
      for (k = 0; k < 100; k++) {
        x = 22 + 14.4 * (k % 10);
        y = 183 - 14.4 * Math.floor(k / 10);
        out += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="4.6" ' +
          (k < full ? ink("fill", BLUE) : 'fill="none" stroke-width="1.2" ' + ink("stroke", BROWN)) + "/>";
      }
      out += text("num", 87, 30, vi ? "tròn đặc: trong nước" : "full: in the water") + text("num", 87, 210, vi ? "tròn rỗng: đã sang B" : "open: gone to B");
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1);
      for (p = 0; p <= 100; p += 20) out += line("axis", X0 - 4, Y(p), X0, Y(p)) + text("num", X0 - 7, Y(p) + 3.5, p, "end");
      out += line("", X0, Y(m.floor), X1, Y(m.floor), ' stroke-width="1.3" stroke-dasharray="5 4" ' + ink("stroke", "#374151"));
      for (k = 1; k <= 10; k++) {
        x = X(k);
        y = Y(left(v.much, k));
        out += text("num", x, Y0 + 15, k);
        if (k === v.n) out += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="8" fill="none" stroke-width="1.6" ' + ink("stroke", BLUE) + "/>";
        out += '<path d="M' + (x - 3.6).toFixed(1) + " " + (y - 3.6).toFixed(1) + "l7.2 7.2m0 -7.2l-7.2 7.2\" fill=\"none\" stroke-width=\"1.8\" " + ink("stroke", BLUE) + "/>";
      }
      out += text("num", X0 + 2, 16, vi ? "còn trong nước, %" : "left in the water, %", "start");
      return out + text("num", (X0 + X1) / 2, 224, vi ? "số phần" : "number of portions");
    },
  };
})());
