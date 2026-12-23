/* E1, chapter 5: cups on a day and the caffeine that is left of them; see figure.yaml. The still picture is
   figs/E1/e1-05-day-of-cups.py. */
chbFigure("day-of-cups", (function () {
  var W = 400, H = 236, CUP = 90, HOURS = [8, 12, 16, 20], T0 = 6, T1 = 24, X0 = 40, X1 = 380, Y0 = 200, TOP = 140, LINE = "#6D28D9", COFFEE = "#5B3A1E";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function px(h) { return X0 + ((X1 - X0) * (h - T0)) / (T1 - T0); }
  function cups(v) { return [v.a, v.b, v.c, v.d]; }
  function one(n, from, h, half) { return h < from ? 0 : n * CUP * Math.pow(0.5, (h - from) / half); }
  function left(n, h, half) { return n.reduce(function (s, k, i) { return s + one(k, HOURS[i], h, half); }, 0); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = cups(v), night = left(n, 23, v.half), total = CUP * (v.a + v.b + v.c + v.d), i, last = -1, share = 0;
      for (i = 0; i < 4; i++) if (n[i]) last = i;
      if (last >= 0) share = Math.round((100 * one(n[last], HOURS[last], 23, v.half)) / night);
      return { night: night, total: total, share: share, say: last < 0 ? "none" : total > 400 ? "much" : share >= 50 ? "last" : "early" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = cups(v), top = 100, i, j, k, h, x, y, d = "";
      function py(mg) { return Y0 - (TOP * mg) / top; }
      for (i = 0; i < 4; i++) top = Math.max(top, left(n, HOURS[i], v.half));
      top = Math.ceil(top / 100) * 100;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k <= 2; k++) out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(py((top * k) / 2) + 4) + '" text-anchor="end">' + (top * k) / 2 + "</text>");
      for (k = 0; k < 5; k++) { h = [8, 12, 16, 20, 23][k]; out.push('<text class="num" x="' + t.f2(px(h)) + '" y="' + (Y0 + 14) + '" text-anchor="middle">' + h + "</text>"); }
      out.push('<text class="num" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 30) + '" text-anchor="middle">' + (vi ? "giờ trong ngày" : "hour of the day") + '</text><text class="num" x="4" y="14">' +
        (vi ? "mg caffeine trong cơ thể" : "mg of caffeine in the body") + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y0 - TOP) + '"/>');
      for (i = 0; i < 4; i++) for (j = 0; j < n[i]; j++) {
        x = px(HOURS[i]) - 8 + 20 * j - 10 * (n[i] - 1);
        out.push('<path d="M' + t.f2(x) + ' 24l2 18h12l2 -18z" ' + ink("fill", COFFEE) + '/><path d="M' + t.f2(x + 16) + ' 28h4v8h-5" fill="none" stroke-width="1.6" ' + ink("stroke", COFFEE) + "/>");
      }
      for (i = -1; i < 4; i++) {
        h = i < 0 ? T0 : HOURS[i]; y = i < 3 ? HOURS[i + 1] : T1;
        for (k = 0; k <= 12; k++) { x = h + ((y - h) * k) / 12; d += (d ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(left(n, k === 12 && i < 3 ? x - 1e-6 : x, v.half))); }
      }
      out.push('<path d="' + d + '" fill="none" stroke-width="2.6" stroke-linejoin="round" ' + ink("stroke", LINE) + "/>");
      out.push('<line x1="' + t.f2(px(23)) + '" y1="' + Y0 + '" x2="' + t.f2(px(23)) + '" y2="' + (Y0 - TOP) + '" class="axis" stroke-dasharray="4 4"/>');
      out.push('<circle cx="' + t.f2(px(23)) + '" cy="' + t.f2(py(m.night)) + '" r="5" ' + ink("fill", LINE) + "/>");
      out.push('<text class="lab" x="' + t.f2(px(23) - 8) + '" y="' + (Y0 - TOP - 4) + '" text-anchor="end">' + t.num(m.night, 0) + " mg</text>");
      return out.join("");
    },
  };
})());
