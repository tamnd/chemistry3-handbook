/* P10, chapter 10: a stock that is made at a steady rate and decays, against time in half-lives, with the two streams beside it; see figure.yaml.
   Still picture: figs/P10/p10-10-stock.py. */
chbFigure("up-to-the-limit", (function () {
  var W = 420, H = 270, X0 = 52, X1 = 286, Y0 = 222, Y1 = 40, STOCK = "#0F766E", LOSS = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function stock(t) { return 100 * (1 - Math.pow(2, -t)); }
  function px(t) { return X0 + t / 6 * (X1 - X0); }
  function py(n) { return Y0 - n / 125 * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = stock(v.time);
      return { stock: n, never: 100 * Math.LN2 * v.time, more: 100 - n, say: v.time === 0 ? "empty" : n < 90 ? "climbs" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", end = 1.25 / Math.LN2, high = Y0 - py(100);
      for (k = 0; k <= 100; k += 25) out.push(line(X0 - 4, py(k), X0, py(k), 'class="axis"'), text("num", X0 - 8, py(k) + 4, String(k), "end"));
      for (k = 0; k <= 6; k += 1) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      out.push(line(X0, Y0, X0, Y1, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(text("lab", 8, 22, vi ? "lượng có, % của giới hạn" : "stock, % of the limit", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "thời gian, số chu kì bán rã" : "time, half-lives"));
      out.push(line(X0, py(100), X1, py(100), 'stroke-width="1.4" ' + ink("stroke", GREY)));
      out.push(line(px(0), py(0), px(end), py(125), 'stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", GREY)));
      for (k = 0; k <= 96; k += 1) d += (k ? "L" : "M") + px(k / 16).toFixed(1) + " " + py(stock(k / 16)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", STOCK) + ' d="' + d + '"/>');
      out.push('<circle r="5" ' + ink("fill", STOCK) + ' cx="' + px(v.time).toFixed(1) + '" cy="' + py(m.stock).toFixed(1) + '"/>');
      [[326, 100, STOCK, vi ? "tạo ra" : "made"], [384, m.stock, LOSS, vi ? "mất đi" : "lost"]].forEach(function (q) {
        var h = q[1] / 100 * high;
        out.push('<rect fill-opacity="0.55" ' + ink("fill", q[2]) + ' x="' + (q[0] - 17) + '" y="' + (Y0 - h).toFixed(1) + '" width="34" height="' + h.toFixed(1) + '"/>');
        out.push(text("lab", q[0], Y0 + 17, q[3]), text("num", q[0], Y0 - h - 6, t.num(q[1], 0)));
      });
      out.push(line(300, Y0, 410, Y0, 'class="axis"'), text("lab", 355, 22, vi ? "hai dòng" : "the two streams"));
      return out.join("");
    },
  };
})());
