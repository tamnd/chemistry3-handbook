/* P3, chapter 4: the best round of one mole of a gas with C_V = 5/2 R, in the plane of p and V and in the plane of T and S. The first stroke always goes from 10 to 20 L.
   A dot runs through both planes. See figure.yaml. */
chbFigure("carnot-square", (function () {
  var W = 440, H = 225, Y0 = 180, Y1 = 34, WORK = "#1D4ED8", HEAT = "#BE123C", COLD = "#0E7490", INK = "#5A6470", R = 8.314462618, LN2 = Math.log(2);
  var WORDS = { en: ["volume, L", "pressure, bar", "entropy", "temperature, K", "work"], vi: ["thể tích, L", "áp suất, bar", "entropy", "nhiệt độ, K", "công"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  /* The state after z strokes, 0 to 4: [volume, temperature, entropy above the start in parts of R ln 2]. */
  function state(z, th, tc) {
    var wide = Math.pow(th / tc, 2.5), v, k = Math.min(3, Math.floor(z)), f = z - k;
    if (k === 0) return [10 * Math.pow(2, f), th, f];
    if (k === 1) { v = 20 * Math.pow(wide, f); return [v, th * Math.pow(20 / v, 0.4), 1]; }
    if (k === 2) return [20 * wide * Math.pow(0.5, f), tc, 1 - f];
    v = 10 * Math.pow(wide, 1 - f); return [v, th * Math.pow(10 / v, 0.4), 0];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = R * v.hot * LN2;
      return { heat: q, work: q * (1 - v.cold / v.hot), share: 100 * (1 - v.cold / v.hot), say: ["one", "two", "three", "four"][Math.min(3, Math.floor(v.place))] };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s = state(v.place, v.hot, v.cold), d, all = "", side = [];
      function x(l) { return 40 + 190 * l / 140; }
      function y(p) { return Y0 - (Y0 - Y1) * p / 5.2; }
      function sx(e) { return 310 + 90 * e; }
      function sy(k1) { return Y0 - (Y0 - Y1) * k1 / 650; }
      function text(px, py, a, how) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="' + (how || "middle") + '">' + a + "</text>"); }
      function at(z) { var q = state(z, v.hot, v.cold); return x(q[0]).toFixed(1) + " " + y(R * q[1] / q[0] / 100).toFixed(1); }
      for (k = 0; k < 4; k++) {
        d = "";
        for (var i = 0; i <= 30; i++) { d += (i ? "L" : "M") + at(Math.min(k + i / 30, 4)); all += (all ? "L" : "M") + at(Math.min(k + i / 30, 4)); }
        side.push('<path d="' + d + '" fill="none" stroke-width="2.4" style="' + ink("stroke", [HEAT, INK, COLD, INK][k]) + '"/>');
      }
      o.push('<path d="' + all + 'Z" stroke="none" style="' + ink("fill", WORK, 25) + '"/>' + side.join(""));
      o.push('<rect x="' + sx(0) + '" y="' + sy(v.hot).toFixed(1) + '" width="90" height="' + (sy(v.cold) - sy(v.hot)).toFixed(1) + '" stroke="none" style="' + ink("fill", WORK, 25) + '"/>');
      [[0, v.hot, 1, v.hot, HEAT], [1, v.hot, 1, v.cold, INK], [1, v.cold, 0, v.cold, COLD], [0, v.cold, 0, v.hot, INK]].forEach(function (q) {
        o.push('<line x1="' + sx(q[0]) + '" y1="' + sy(q[1]).toFixed(1) + '" x2="' + sx(q[2]) + '" y2="' + sy(q[3]).toFixed(1) + '" stroke-width="2.4" style="' + ink("stroke", q[4]) + '"/>');
      });
      o.push('<path d="M40 ' + (Y1 - 8) + "V" + Y0 + "H236M290 " + (Y1 - 8) + "V" + Y0 + 'H424" fill="none" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      [0, 1, 2, 3, 4, 5].forEach(function (p) { text(34, y(p) + 4, p, "end"); });
      [0, 50, 100].forEach(function (l) { text(x(l), Y0 + 16, l); });
      [0, 200, 400, 600].forEach(function (a) { text(284, sy(a) + 4, a, "end"); });
      text(135, Y0 + 36, w[0]); text(12, 17, w[1], "start"); text(357, Y0 + 36, w[2]); text(262, 17, w[3], "start");
      if (v.hot - v.cold > 90) text(sx(0.5), (sy(v.hot) + sy(v.cold)) / 2 + 4, w[4]);
      [[x(s[0]), y(R * s[1] / s[0] / 100)], [sx(s[2]), sy(s[1])]].forEach(function (q) {
        o.push('<circle cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="6" stroke-width="2" style="' + ink("fill", WORK, 35) + ";" + ink("stroke", INK) + '"/>');
      });
      return o.join("");
    },
  };
})());
