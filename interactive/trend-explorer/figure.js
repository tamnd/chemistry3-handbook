/* P1, chapter 8: one property along a row or down a column, with the steps against the trend in brown; see figure.yaml.
   The still picture is figs/P1/p1-08-trend-explorer.py. */
chbFigure("trend-explorer", (function () {
  var W = 400, H = 220, AGAINST = "#B3471B", GOOD = "#0F6868", X0 = 24, STEP = 47, Y0 = 178, TALL = 118;
  // radius (pm), effective charge, ionization energy (eV), electron affinity (eV), electronegativity
  var DATA = {
    H: [31, 1, 13.598, 0.754, 2.2], He: [28, 1.7, 24.587, 0, null], Li: [128, 1.3, 5.392, 0.618, 0.98],
    Be: [96, 1.95, 9.323, 0, 1.57], B: [84, 2.6, 8.298, 0.28, 2.04], C: [76, 3.25, 11.26, 1.262, 2.55],
    N: [71, 3.9, 14.534, 0, 3.04], O: [66, 4.55, 13.618, 1.461, 3.44], F: [57, 5.2, 17.423, 3.401, 3.98],
    Ne: [58, 5.85, 21.565, 0, null], Na: [166, 2.2, 5.139, 0.548, 0.93], Mg: [141, 2.85, 7.646, 0, 1.31],
    Al: [121, 3.5, 5.986, 0.434, 1.61], Si: [111, 4.15, 8.152, 1.39, 1.9], P: [107, 4.8, 10.487, 0.747, 2.19],
    S: [105, 5.45, 10.36, 2.077, 2.58], Cl: [102, 6.1, 12.968, 3.613, 3.16], Ar: [106, 6.75, 15.76, 0, null],
    K: [203, 2.2, 4.341, 0.501, 0.82], Ca: [176, 2.85, 6.113, 0.025, 1], Ga: [122, 5, 5.999, 0.3, 1.81],
    Ge: [120, 5.65, 7.899, 1.233, 2.01], As: [119, 6.3, 9.789, 0.805, 2.18], Se: [120, 6.95, 9.752, 2.021, 2.55],
    Br: [120, 7.6, 11.814, 3.364, 2.96], Kr: [116, 8.25, 14, 0, 3],
  };
  var LINES = ["Li Be B C N O F Ne", "Na Mg Al Si P S Cl Ar", "K Ca Ga Ge As Se Br Kr", "H Li Na K", "Be Mg Ca", "B Al Ga", "C Si Ge",
    "N P As", "O S Se", "F Cl Br", "He Ne Ar Kr"];
  // the direction of the trend along a row and down a column
  var ROW = [-1, 1, 1, 1, 1], COLUMN = [1, 1, -1, -1, -1], TOP = [203, 8.25, 24.587, 3.613, 3.98], DIGITS = [0, 2, 1, 1, 2];
  var NAME = {
    en: ["covalent radius (pm)", "effective nuclear charge, rules of Slater", "first ionization energy (eV)", "electron affinity (eV)",
      "electronegativity, scale of Pauling"],
    vi: ["bán kính cộng hoá trị (pm)", "điện tích hạt nhân hiệu dụng, quy tắc Slater", "năng lượng ion hoá thứ nhất (eV)",
      "ái lực electron (eV)", "độ âm điện, thang Pauling"],
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var names = LINES[v.w - 1].split(" "), k = v.p - 1, way = (v.w < 4 ? ROW : COLUMN)[k], bad = {}, who = [], i, a, b, gap = 0;
      for (i = 0; i < names.length; i++) {
        b = DATA[names[i]][k];
        if (b === null) gap++;
        a = i ? DATA[names[i - 1]][k] : null;
        if (a !== null && b !== null && (b - a) * way < 0) { bad[names[i]] = true; who.push(names[i]); }
      }
      return { names: names, bad: bad, who: who.join(", "), against: who.length,
        say: who.length ? "breaks" : gap > 1 ? "few" : v.p === 2 && v.w > 3 ? "shield" : "fits" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k = v.p - 1, i, s, x, h, e;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", W / 2, 20, NAME[vi ? "vi" : "en"][k]));
      for (i = 0; i < m.names.length; i++) {
        s = m.names[i]; e = DATA[s][k]; x = X0 + STEP * i;
        out.push(text("lab", x + 15, Y0 + 18, s));
        if (!e) { out.push(text("num", x + 15, Y0 - 6, e === null ? (vi ? "không có" : "no value") : (vi ? "không" : "none"))); continue; }
        h = TALL * e / TOP[k];
        out.push('<rect x="' + x + '" y="' + t.f2(Y0 - h) + '" width="30" height="' + t.f2(h) + '" fill-opacity="0.7" ' +
          ink("fill", m.bad[s] ? AGAINST : GOOD) + "/>");
        out.push(text("num", x + 15, t.f2(Y0 - h - 5), t.num(e, DIGITS[k])));
      }
      out.push('<line class="axis" x1="16" y1="' + Y0 + '" x2="' + (W - 12) + '" y2="' + Y0 + '"/>');
      out.push(text("num", W / 2, Y0 + 36, v.w < 4 ? (vi ? "chu kì " : "row ") + (v.w + 1) + ", " + (vi ? "từ trái sang phải" : "from left to right")
        : (vi ? "nhóm " : "group ") + [1, 2, 13, 14, 15, 16, 17, 18][v.w - 4] + ", " + (vi ? "từ trên xuống dưới" : "from the top down")));
      return out.join("");
    },
  };
})());
