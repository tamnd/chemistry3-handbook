/* P10, chapter 3: ten simulated games with N dice, where every 6 goes out, beside the mean N(5/6)^n; see figure.yaml. The chance comes from the small
   generator mulberry32 with one fixed seed for each game, so each reader sees the same games. Still picture: figs/P10/p10-03-law.py. */
chbFigure("thousand-dice", (function () {
  var W = 420, H = 270, X0 = 52, X1 = 404, Y0 = 222, Y1 = 28, GAME = "#0F766E", GREY = "#6B7280", SIZES = [10, 30, 100, 300, 1000, 3000, 10000], kept = {};
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function chance(seed) {
    return function () {
      var t;
      seed = (seed + 0x6D2B79F5) | 0;
      t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function games(size) {
    var all = [], g, n, k, left, out, next, row;
    if (kept[size]) return kept[size];
    for (g = 1; g <= 10; g += 1) {
      next = chance(7919 * size + 104729 * g);
      left = SIZES[size - 1];
      row = [left];
      for (n = 1; n <= 20; n += 1) {
        out = 0;
        for (k = 0; k < left; k += 1) if (Math.floor(6 * next()) === 5) out += 1;
        left -= out;
        row.push(left);
      }
      all.push(row);
    }
    kept[size] = all;
    return all;
  }
  function px(n) { return X0 + n / 20 * (X1 - X0); }
  function py(s) { return Y0 - s * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dice = SIZES[v.size - 1], share = Math.pow(5 / 6, v.n), now = games(v.size).map(function (g) { return g[v.n]; }), doubt = Math.sqrt((1 - share) / (dice * share));
      return { dice: dice, mean: dice * share, least: Math.min.apply(null, now), most: Math.max.apply(null, now), say: doubt > 0.25 ? "none" : doubt > 0.05 ? "nearly" : "clock" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      for (k = 0; k <= 4; k += 1) out.push(line(X0 - 4, py(k / 4), X0, py(k / 4), 'class="axis"'), text("num", X0 - 8, py(k / 4) + 4, String(25 * k), "end"));
      for (k = 0; k <= 20; k += 5) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      out.push(line(X0, Y0, X0, Y1, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(text("lab", 8, 14, vi ? "số xúc xắc còn lại, phần trăm" : "dice that are left, percent", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "số lần gieo" : "number of throws"));
      games(v.size).forEach(function (g) {
        var p = g.map(function (n, i) { return (i ? "L" : "M") + px(i).toFixed(1) + " " + py(n / m.dice).toFixed(1); }).join("");
        out.push('<path fill="none" stroke-width="1.3" stroke-opacity="0.55" ' + ink("stroke", GAME) + ' d="' + p + '"/>');
      });
      for (k = 0; k <= 80; k += 1) d += (k ? "L" : "M") + px(k / 4).toFixed(1) + " " + py(Math.pow(5 / 6, k / 4)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.4" stroke="currentColor" d="' + d + '"/>');
      out.push(line(px(v.n), Y0, px(v.n), 78, 'stroke-dasharray="5 4" ' + ink("stroke", GREY)));
      out.push('<circle r="4.5" fill="currentColor" cx="' + px(v.n).toFixed(1) + '" cy="' + py(m.mean / m.dice).toFixed(1) + '"/>');
      out.push(text("lab", X1, 44, vi ? "nét đậm: trung bình" : "dark: the mean", "end"), text("lab", X1, 62, vi ? "nét nhạt: mười ván, mô phỏng" : "pale: ten games, simulated", "end"));
      return out.join("");
    },
  };
})());
