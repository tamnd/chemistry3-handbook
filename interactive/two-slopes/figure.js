/* M2, chapter 9: the conductivity of salt with foreign ions of charge two against 1/T, relative to pure salt at 1000 K. Model with a pair of 2.12 eV and 6.2 k
   and a jump of 0.80 eV. The still twin is figs/M2/m2-09-two-slopes.py. */
chbFigure("two-slopes", (function () {
  var W = 440, H = 330, X = 52, Y = 268, KB = 8.617333e-5, TS = [1000, 900, 800, 700, 600, 500];
  function own(t) { return Math.exp(3.1 - 2.12 / (2 * KB * t)); }
  function share(t, d) { return d / 2 + Math.sqrt(d * d / 4 + own(t) * own(t)); }
  function flow(t, d) { return Math.log(share(t, d) / own(1000)) / Math.LN10 - 0.80 / KB * (1 / t - 1 / 1000) / Math.LN10; }
  function px(t) { return X + 330 * (1000 / t - 0.92) / 1.1; }
  function py(b) { return Y - 236 * (b + 10) / 11; }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = v.dirt * 1e-6, a = own(v.t), x = share(v.t, d);
      return { x: x * 1e6, own: a * 1e6, times: x / a, say: v.dirt === 0 ? "pure" : a > 3 * d ? "own" : a > d / 3 ? "both" : "dirt" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d = v.dirt * 1e-6;
      function word(x, y, s, a, extra) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "start") + '" ' + (extra || "") + ">" + s + "</text>"; }
      function seg(x0, y0, x1, y1, w) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" stroke="#9CA3AF" stroke-width="' + w + '"/>'; }
      function line(c, ink) {
        var p = [], u;
        for (u = 0.93; u < 2.001; u += 0.01) p.push(px(1000 / u).toFixed(1) + "," + py(flow(1000 / u, c)).toFixed(1));
        return '<polyline fill="none" ' + ink + ' points="' + p.join(" ") + '"/>';
      }
      for (k = -10; k <= 0; k += 2) out += seg(X, py(k), X + 330, py(k), k === -10 ? 1 : 0.4) + word(X - 8, py(k) + 4, k === 0 ? "1" : '10<tspan font-size="75%" dy="-5">\u2212' + -k + "</tspan>", "end");
      TS.forEach(function (a) { out += seg(px(a), Y, px(a), Y + 5, 1) + word(px(a), Y + 20, a, "middle"); });
      out += word(X, 16, vi ? "độ dẫn điện × T, so với muối tinh khiết ở 1000 K" : "conductivity × T, against pure salt at 1000 K") + word(X + 330, Y + 44, vi ? "nhiệt độ (K)" : "temperature in K", "end");
      out += line(0, 'stroke="#9CA3AF" stroke-width="2" stroke-dasharray="5 4"') + line(d, mix("stroke", "#BE123C") + ' stroke-width="2.6"');
      out += word(px(500) + 10, py(-9.4) + 4, vi ? "tinh khiết" : "pure", "start");
      return out + '<circle cx="' + px(v.t).toFixed(1) + '" cy="' + py(flow(v.t, d)).toFixed(1) + '" r="6" ' + mix("fill", "#B45309") + "/>";
    },
  };
})());
