/* P8, chapter 7: from the step of a curve to the list of the widths. Round holes in nitrogen at 77 K, 0.50 mL/g in all, on the way
   down; see figure.yaml. The still picture is figs/P8/p8-07-plots.py (to_list). */
chbFigure("step-to-list", (function () {
  var W = 420, H = 286, X0 = 40, X1 = 408, A0 = 112, A1 = 26, B0 = 246, B1 = 172, SEAT = "#15803D", WATER = "#0369A1", N = 121;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function coat(x) { return 0.354 * Math.pow(5 / -Math.log(x), 1 / 3); }
  function width(x) { return 2 * (0.953 / -Math.log(x) + coat(x)); }
  function rest(d) {
    var a = 1e-4, b = 1 - 1e-7, k, m;
    for (k = 0; k < 50; k += 1) { m = (a + b) / 2; if (width(m) < d) a = m; else b = m; }
    return a;
  }
  function px(x) { return X0 + (X1 - X0) * (x - 0.3) / 0.7; }
  function pn(n) { return A0 - (A0 - A1) * n / 16; }
  function pd(d) { return X0 + (X1 - X0) * (d - 2) / 16; }
  function pq(q) { return B0 - (B0 - B1) * q / 0.85; }
  function room(x0, x1, y0, y1) { return '<rect x="' + x0.toFixed(1) + '" y="' + y1 + '" width="' + (x1 - x0).toFixed(1) + '" height="' + (y0 - y1) + '" fill-opacity="0.18" ' + ink("fill", SEAT) + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var holes = [], bars = {}, sum = 0, k, d, z, i, top = 0;
      for (k = 0; k < N; k += 1) { z = -2.5 + 5 * k / (N - 1); holes.push([v.d + z * v.s, Math.exp(-z * z / 2)]); sum += holes[k][1]; }
      holes.forEach(function (h) {
        h[1] *= 0.5 / sum;
        i = Math.floor(2 * h[0] + 0.5 + 1e-9);
        bars[i] = (bars[i] || 0) + 2 * h[1];
      });
      for (i in bars) top = Math.max(top, bars[i]);
      return { mid: rest(v.d), low: rest(v.d - v.s), high: rest(v.d + v.s), top: top, bars: bars, holes: holes, say: v.s <= 0.4 ? "alike" : v.s < 0.9 ? "some" : "spread" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], full = m.holes.map(function (h) { return rest(h[0]); }), k, x, n, d = [], i;
      out.push(text("lab", 4, 14, vi ? "nitơ được giữ, mmol/g" : "nitrogen held, mmol/g", "start"));
      out.push(room(px(m.low), px(m.high), A0, A1), room(pd(v.d - v.s), pd(v.d + v.s), B0, B1));
      [0, 5, 10, 15].forEach(function (q) { out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + pn(q).toFixed(1) + '" y2="' + pn(q).toFixed(1) + '"/>', text("num", X0 - 5, pn(q) + 4, t.num(q, 0), "end")); });
      [0.4, 0.6, 0.8, 1].forEach(function (q) { out.push(text("num", px(q), A0 + 14, t.num(q, 1))); });
      out.push(text("lab", (X0 + X1) / 2, A0 + 30, vi ? "áp suất tương đối x, giảm dần từ phải sang" : "relative pressure x, down from the right"));
      for (k = 0; k <= 300; k += 1) {
        x = 0.3 + 0.69 * k / 300;
        n = 0;
        for (i = 0; i < N; i += 1) n += m.holes[i][1] * (x >= full[i] ? 1 : 1 - Math.pow(1 - 2 * coat(x) / m.holes[i][0], 2)) / 0.0346;
        d.push((k ? "L" : "M") + px(x).toFixed(1) + " " + pn(n).toFixed(1));
      }
      out.push('<path fill="none" stroke-width="2.2" ' + ink("stroke", WATER) + ' d="' + d.join("") + '"/>');
      out.push(text("lab", 4, B1 - 12, vi ? "danh sách: thể tích cho mỗi nanômét, mL/(g nm)" : "the list: volume for each nanometre, mL/(g nm)", "start"));
      [0, 0.4, 0.8].forEach(function (q) { out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + pq(q).toFixed(1) + '" y2="' + pq(q).toFixed(1) + '"/>', text("num", X0 - 5, pq(q) + 4, t.num(q, 1), "end")); });
      for (i in m.bars) out.push('<rect x="' + pd(i / 2 - 0.25).toFixed(1) + '" y="' + pq(m.bars[i]).toFixed(1) + '" width="' + (pd(0.5) - pd(0)).toFixed(1) + '" height="' + (B0 - pq(m.bars[i])).toFixed(1) + '" fill-opacity="0.65" stroke-width="0.8" stroke="' + SEAT + '" ' + ink("fill", SEAT) + "/>");
      [4, 8, 12, 16].forEach(function (q) { out.push(text("num", pd(q), B0 + 14, t.num(q, 0))); });
      out.push(text("lab", (X0 + X1) / 2, B0 + 30, vi ? "bề rộng d, nm" : "width d, nm"));
      [[A0, A1], [B0, B1]].forEach(function (q) { out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + q[0] + '" y2="' + q[0] + '"/>', '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + q[0] + '" y2="' + q[1] + '"/>'); });
      return out.join("");
    },
  };
})());
