/* P10, chapter 10: molybdenum-99 and technetium-99m during five days, with a wash after each interval that the reader chooses; see figure.yaml.
   Still picture: figs/P10/p10-10-box.py. */
chbFigure("cow-of-each-morning", (function () {
  var W = 420, H = 270, X0 = 46, X1 = 404, Y0 = 222, Y1 = 48, END = 120, MOTHER = "#0F766E", CHILD = "#C2410C";
  var A = Math.LN2 / 65.924, B = Math.LN2 / 6.0072, SHARE = 0.876;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function mother(h) { return Math.exp(-A * h); }
  function child(h) { return SHARE * B / (B - A) * (Math.exp(-A * h) - Math.exp(-B * h)); }
  function px(h) { return X0 + h / END * (X1 - X0); }
  function py(n) { return Y0 - n * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.floor(END / v.gap), k, sum = 0;
      for (k = 0; k < n; k += 1) sum += mother(k * v.gap) * child(v.gap);
      return { first: child(v.gap), washes: n, sum: sum, say: v.gap < 18 ? "often" : v.gap <= 30 ? "day" : "rare" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s, h, stop, d = "";
      for (k = 0; k <= 4; k += 1) out.push(line(X0 - 4, py(k / 4), X0, py(k / 4), 'class="axis"'), text("num", X0 - 8, py(k / 4) + 4, t.num(k / 4, 2), "end"));
      for (k = 0; k <= END; k += 24) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      out.push(line(X0, Y0, X0, Y1, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(text("lab", 8, 36, vi ? "hoạt độ" : "activity", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "số giờ sau tám giờ sáng thứ Hai" : "hours after Monday at eight"));
      out.push(line(100, 12, 122, 12, 'stroke-width="2.6" ' + ink("stroke", MOTHER)), text("lab", 128, 16, vi ? "molypden-99" : "molybdenum-99", "start"));
      out.push(line(250, 12, 272, 12, 'stroke-width="2.6" ' + ink("stroke", CHILD)), text("lab", 278, 16, vi ? "tecneti-99m" : "technetium-99m", "start"));
      for (k = 0; k <= 60; k += 1) d += (k ? "L" : "M") + px(2 * k).toFixed(1) + " " + py(mother(2 * k)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", MOTHER) + ' d="' + d + '"/>');
      for (s = 0; s < END; s += v.gap) {
        stop = Math.min(v.gap, END - s);
        d = "";
        for (k = 0; k <= 40; k += 1) { h = stop * k / 40; d += (k ? "L" : "M") + px(s + h).toFixed(1) + " " + py(mother(s) * child(h)).toFixed(1); }
        if (stop === v.gap) d += "L" + px(s + stop).toFixed(1) + " " + Y0;
        out.push('<path fill="none" stroke-width="2.2" stroke-linejoin="round" ' + ink("stroke", CHILD) + ' d="' + d + '"/>');
        if (stop === v.gap) out.push('<circle r="3.4" ' + ink("fill", CHILD) + ' cx="' + px(s + stop).toFixed(1) + '" cy="' + py(mother(s) * child(stop)).toFixed(1) + '"/>');
      }
      return out.join("");
    },
  };
})());
