/* P9, chapter 6: three glasses after the same flash, two of them with the same brightness; see figure.yaml. */
chbFigure("same-glow-other-clock", (function () {
  var W = 480, H = 320, X0 = 52, X1 = 466, Y0 = 268, Y1 = 34, HUE = ["#6B7280", "#1D4ED8", "#1D4ED8"], AXIS = "#475569", SAY = ["alone", "pairs", "clash"], LIFE = [10, 10, 5], ALL = [4000, 2000, 2000];
  // photons in boxes of 2 ns
  var DATA = [[714, 624, 465, 389, 320, 253, 216, 170, 176, 121, 99, 88, 75, 49, 49, 27, 34, 26, 13, 15],
    [345, 259, 259, 208, 168, 146, 102, 95, 68, 77, 43, 36, 37, 27, 27, 19, 16, 17, 13, 4],
    [644, 470, 306, 174, 118, 95, 59, 44, 26, 18, 14, 8, 9, 7, 1, 2, 1, 2, 0, 0]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function px(u) { return X0 + (X1 - X0) * u / 40; }
  function py(v) { return Y0 - (Y0 - Y1) * v / 800; }
  function seg(a, b, c, d, hex, wide) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + ink("stroke", hex) + ";stroke-width:" + wide + '"/>'; }
  function curve(i, wide) {
    var pts = [], k;
    for (k = 0; k <= 80; k += 1) pts.push(px(k / 2).toFixed(1) + "," + py(2 * ALL[i] / LIFE[i] * Math.exp(-k / 2 / LIFE[i])).toFixed(1));
    return '<polyline points="' + pts.join(" ") + '" style="fill:none;stroke-width:' + wide + ";" + ink("stroke", HUE[i]) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var i = Math.round(v.step) - 1; return { first: DATA[i][0], total: DATA[i].reduce(function (a, b) { return a + b; }, 0), life: LIFE[i], say: SAY[i] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i = Math.round(v.step) - 1, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      var names = vi ? ["kh\u00f4ng c\u00f3 ch\u1ea5t d\u1eadp t\u1eaft", "c\u1eb7p trong b\u00f3ng t\u1ed1i", "va ch\u1ea1m"] : ["without a partner", "pairs in the dark", "collisions"];
      for (k = 0; k <= 4; k += 1) out += seg(px(10 * k), Y0, px(10 * k), Y0 + 5, AXIS, 1) + word(px(10 * k), Y0 + 20, String(10 * k), "middle") + word(X0 - 7, py(200 * k) + 5, String(200 * k), "end") + seg(X0 - 5, py(200 * k), X0, py(200 * k), AXIS, 1);
      out += seg(X0, Y0, X1, Y0, AXIS, 1) + seg(X0, Y0, X0, Y1, AXIS, 1) + word((X0 + X1) / 2, Y0 + 42, vi ? "th\u1eddi gian sau ch\u1edbp s\u00e1ng, ns" : "time after the flash, ns", "middle") + word(6, 20, vi ? "s\u1ed1 photon trong 2 ns" : "photons in 2 ns", "start");
      out += curve(0, i ? 1.5 : 2.5) + (i ? curve(i, 2.5) : "");
      DATA[i].forEach(function (n, k) { out += '<circle cx="' + t.f2(px(2 * k + 1)) + '" cy="' + t.f2(py(n)) + '" r="4" style="fill:var(--bg, #fff);stroke-width:1.8;' + ink("stroke", HUE[i]) + '"/>'; });
      out += word(px(39), py(720), names[i], "end", HUE[i], true) + word(px(39), py(630), (vi ? "s\u1ed1ng " : "lives ") + LIFE[i] + " ns", "end", HUE[i]);
      if (i) out += word(px(39), py(540), vi ? "x\u00e1m: kh\u00f4ng c\u00f3 ch\u1ea5t d\u1eadp t\u1eaft" : "grey: without a partner", "end", HUE[0]);
      return out;
    },
  };
})());
