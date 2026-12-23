/* F2, chapter 6: the share of a reagent that waits in a flask, against time, for a chosen time of addition and a chosen
   half-life. The still twin is figs/F2/f2-06-how-much-waits.py. */
chbFigure("drip-or-pour", (function () {
  var W = 420, H = 250, X0 = 44, X1 = 330, Y0 = 206, Y1 = 28, END = 180, HOT = "#B3471B", COLD = "#1D4ED8", ALL = 10000 / (100 * 4.18);

  function waiting(t, T, h) {
    var k = Math.log(2) / h, a = (1 - Math.exp(-k * Math.min(t, T))) / (k * T);
    return t <= T ? a : a * Math.exp(-k * (t - T));
  }
  function px(t) { return X0 + t / END * (X1 - X0); }
  function py(s) { return Y0 - s * (Y0 - Y1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 72%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (extra || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = waiting(v.T, v.T, v.h);
      return { wait: 100 * w, warm: ALL * w, power: 10000 * (1 - w) / (60 * v.T), say: w < 0.1 ? "little" : w < 0.4 ? "some" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", k, s, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + (px(v.T) - X0).toFixed(1) + '" height="' + (Y0 - Y1) + '" fill="#8A949E" fill-opacity="0.2"/>');
      for (s = 0; s <= 1; s += 0.5) {
        out.push('<line class="' + (s ? "grid" : "axis") + '" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(s) + '" y2="' + py(s) + '"/>');
        out.push(text("tick", X0 - 5, py(s) + 4, 100 * s, "end"));
      }
      for (k = 0; k <= END; k += 30) out.push(text("tick", px(k), Y0 + 15, k));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "phút" : "minutes"));
      out.push(text("lab", 4, 15, vi ? "phần trăm còn chờ, vùng xám: đang cho chất" : "percent that waits; grey: the addition", "start"));
      for (k = 0; k <= 360; k++) d += (k ? "L" : "M") + px(k / 2).toFixed(1) + " " + py(waiting(k / 2, v.T, v.h)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", COLD) + ' d="' + d + '"/>');
      out.push('<circle ' + ink("fill", COLD) + ' cx="' + px(v.T).toFixed(1) + '" cy="' + py(m.wait / 100).toFixed(1) + '" r="4.5"/>');
      // a bar for the warming that waits, 24 K for the whole reagent
      y = py(m.wait / 100);
      out.push('<rect x="362" y="' + Y1 + '" width="22" height="' + (Y0 - Y1) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      out.push('<rect x="362" y="' + y.toFixed(1) + '" width="22" height="' + (Y0 - y).toFixed(1) + '" ' + ink("fill", HOT) + ' fill-opacity="0.8"/>');
      out.push(text("tick", 373, Y1 - 6, "24 K"));
      out.push(text("lab", 373, Y0 + 34, Math.round(m.warm) + " K", "middle", ink("fill", HOT)));
      return out.join("");
    },
  };
})());
