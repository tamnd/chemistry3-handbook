/* P10, chapter 1: the share of polonium-210 against the days; see figure.yaml. Still picture: figs/P10/p10-01-times.py (polonium). */
chbFigure("polonium-fades", (function () {
  var W = 430, H = 262, X0 = 46, X1 = 414, Y0 = 214, Y1 = 34, HALF = 138.376, LINE = "#0F6868", MARK = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function left(t) { return 100 * Math.pow(0.5, t / HALF); }
  function px(t) { return X0 + t / 600 * (X1 - X0); }
  function py(s) { return Y0 - s / 100 * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.day / HALF;
      return { share: left(v.day), halvings: n, say: n < 1 ? "first" : n < 2 ? "second" : "later" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", x = px(v.day), y = py(m.share);
      out.push('<rect fill-opacity="0.18" ' + ink("fill", LINE) + ' x="' + X0 + '" y="' + y.toFixed(1) + '" width="' + (x - X0).toFixed(1) + '" height="' + (Y0 - y).toFixed(1) + '"/>');
      for (k = 1; k <= 4; k += 1) out.push('<line stroke-dasharray="4 4" ' + ink("stroke", GREY) + ' x1="' + px(k * HALF).toFixed(1) + '" x2="' + px(k * HALF).toFixed(1) + '" y1="' + Y0 + '" y2="' + py(200 / Math.pow(2, k)).toFixed(1) + '"/>');
      for (k = 0; k <= 100; k += 25) out.push('<line class="axis" x1="' + (X0 - 4) + '" x2="' + X0 + '" y1="' + py(k) + '" y2="' + py(k) + '"/>', text("num", X0 - 8, py(k) + 4, String(k), "end"));
      for (k = 0; k <= 600; k += 100) out.push('<line class="axis" x1="' + px(k).toFixed(1) + '" x2="' + px(k).toFixed(1) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>', text("num", px(k), Y0 + 18, String(k)));
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      out.push(text("lab", 8, 16, vi ? "phần còn lại, phần trăm" : "what is left, percent", "start"), text("lab", (X0 + X1) / 2, 254, vi ? "ngày" : "days"));
      for (k = 0; k <= 600; k += 6) d += (k ? "L" : "M") + px(k).toFixed(1) + " " + py(left(k)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", LINE) + ' d="' + d + '"/>', text("lab", px(330), py(62), vi ? "mô hình" : "model"));
      out.push('<circle r="5.5" ' + ink("fill", MARK) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>', text("lab", Math.min(x + 10, 372), Math.max(y - 9, 38), t.num(m.share, 1), "start"));
      return out.join("");
    },
  };
})());
