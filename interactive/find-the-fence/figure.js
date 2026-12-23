/* S13, chapter 6: the reader moves a fence along the prices of an atom without a name; see figure.yaml. The still picture is
   figs/S13/s13-06-find-the-fence.py. */
chbFigure("find-the-fence", (function () {
  var W = 400, H = 226, BAR = "#1D4ED8", WOOD = "#7C2D12", X0 = 24, X1 = 384, Y0 = 186, TOP = 140;
  var PRICE = [
    [11.2603, 24.3831, 47.8878, 64.4935, 392.0906, 489.9932], [5.3917, 75.6401, 122.4544],
    [8.1517, 16.3458, 33.493, 45.1418, 166.767, 205.279, 246.57, 303.59],
    [17.4228, 34.9708, 62.708, 87.175, 114.249, 157.1631, 185.1868, 953.8983, 1103.1175],
    [21.5645, 40.963, 63.4233, 97.19, 126.247, 157.934, 207.271, 239.097, 1195.8082, 1362.1993],
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = PRICE[v.a - 1], i, best = 1, q = v.k < p.length ? p[v.k] / p[v.k - 1] : 0;
      for (i = 1; i < p.length; i++) if (p[i] / p[i - 1] > p[best] / p[best - 1]) best = i;
      return { times: q, outer: best, say: !q ? "end" : v.k === best ? (best === 1 ? "one" : "leap") : q > 2 ? "other" : "small" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", p = PRICE[v.a - 1], n = p.length, i, x, h, slot = Math.min(60, (X1 - X0) / n), k = Math.min(v.k, n), hit = m.say === "leap" || m.say === "one";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<text class="num" x="' + X0 + '" y="16">' + (vi ? "Giá (eV)" : "Price (eV)") + "</text>");
      for (i = 0; i < n; i++) {
        x = X0 + slot * i; h = (TOP * p[i]) / p[n - 1];
        out.push('<rect x="' + t.f2(x + 0.15 * slot) + '" y="' + t.f2(Y0 - h) + '" width="' + t.f2(0.7 * slot) + '" height="' + t.f2(h) + '" stroke-width="1" fill-opacity="' + (i < k ? 0.25 : 0.7) + '" fill="' + BAR + '" ' + ink("stroke", BAR) + "/>");
        out.push(text("num", t.f2(x + slot / 2), t.f2(Y0 - h - 5), t.num(p[i], p[i] < 10 ? 2 : p[i] < 100 ? 1 : 0)));
        out.push(text("num", t.f2(x + slot / 2), Y0 + 14, i + 1));
      }
      x = X0 + slot * k;
      out.push('<path d="M' + t.f2(x) + " " + Y0 + "V" + (Y0 - 104) + "M" + t.f2(x - 5) + " " + (Y0 - 76) + "h10M" + t.f2(x - 5) + " " + (Y0 - 92) + 'h10" fill="none" stroke-width="' + (hit ? 4 : 2.6) + '" ' +
        (hit ? "" : 'stroke-dasharray="5 3" ') + ink("stroke", WOOD) + "/>");
      if (m.times) out.push('<text class="lab" x="' + t.f2(x + (k > 2 ? -6 : 0)) + '" y="' + (Y0 - 110) + '" text-anchor="' + (k > 2 ? "end" : "middle") + '">' + t.num(m.times, 1) + (vi ? " lần" : " times") + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + t.f2(X0 + slot * n) + '" y2="' + Y0 + '"/>');
      out.push(text("num", t.f2(X0 + (slot * n) / 2), Y0 + 32, vi ? "electron thứ mấy" : "which electron"));
      return out.join("");
    },
  };
})());
