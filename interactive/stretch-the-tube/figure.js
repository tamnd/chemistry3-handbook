/* A3, chapter 9: a column that can be stretched, its whole run, and the pair enlarged. See figure.yaml. */
chbFigure("stretch-the-tube", (function () {
  var W = 460, H = 322, X0 = 24, X1 = 440, BLUE = "#1D4ED8", OCHRE = "#A16207", STEEL = "#64748B", GRAIN = "#C9B48A";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = v.length / 150;
      return { gap: Math.sqrt(m), time: 6 * m, push: 120 * m, say: m < 1 ? "short" : m === 1 ? "start" : m < 4 ? "long" : "four" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", times = v.length / 150, s = 0.1 * Math.sqrt(times), second = 6 * times, first = second - 0.4 * times, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var end = X0 + 12 + (X1 - X0 - 24) * v.length / 600, x, j;
      function hills(from, to, y0, high) {
        function px(u) { return X0 + (X1 - X0) * (u - from) / (to - from); }
        [[first, BLUE, ""], [second, OCHRE, ' stroke-dasharray="4 3"']].forEach(function (p) {
          var d = "", k, u;
          for (k = 0; k <= 60; k++) { u = Math.min(to, Math.max(from, p[0] + s * (k - 30) / 7.5)); d += (k ? "L" : "M") + t.f2(px(u)) + " " + t.f2(y0 - high * 0.0577 / s * Math.exp(-(u - p[0]) * (u - p[0]) / (2 * s * s))); }
          out.push('<path d="' + d + 'Z" fill="' + p[1] + '" fill-opacity="0.4" stroke-width="1.2"' + p[2] + " " + ink("stroke", p[1]) + "/>");
        });
        out.push('<line class="axis" x1="' + X0 + '" y1="' + y0 + '" x2="' + X1 + '" y2="' + y0 + '"/>');
        return px;
      }
      out.push(text("lab", 12, 18, vi ? "cột" : "the column", "start"), text("num", X1, 18, vi ? "mô hình" : "model", "end"));
      out.push('<rect x="' + (X0 + 6) + '" y="28" width="' + t.f2(end - X0 - 12) + '" height="26" fill="' + GRAIN + '" fill-opacity="0.35" stroke="' + STEEL + '" stroke-width="1.2"/>');
      for (j = 0, x = X0 + 14; x < end - 10; x += 8, j++) out.push('<circle cx="' + t.f2(x) + '" cy="' + (j % 2 ? 36 : 46) + '" r="4" fill="' + GRAIN + '"/>');
      [X0, end - 6].forEach(function (q) { out.push('<rect x="' + t.f2(q) + '" y="24" width="8" height="34" fill="' + STEEL + '"/>'); });
      out.push(text("lab", 12, 84, vi ? "cả lần chạy" : "the whole run", "start"));
      var px = hills(0, 25, 150, 62);
      for (j = 0; j <= 24; j += 4) out.push('<line class="axis" x1="' + t.f2(px(j)) + '" x2="' + t.f2(px(j)) + '" y1="150" y2="154"/>', text("num", px(j), 167, String(j)));
      out.push(text("lab", X1, 184, vi ? "phút" : "minutes", "end"), text("lab", 12, 206, vi ? "hai đỉnh, phóng to: khung rộng 4 phút" : "the pair, enlarged: a window of 4 minutes", "start"));
      hills((first + second) / 2 - 2, (first + second) / 2 + 2, 300, 84);
      return out.join("");
    },
  };
})());
