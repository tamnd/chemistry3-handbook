/* I2, chapter 12: one ligand is changed, by way of five or of seven neighbours. A drawing with no measured energy. The still pictures are in
   figs/I2/i2-12-ways.py. See figure.yaml. */
chbFigure("six-five-six", (function () {
  var W = 460, H = 310, CX = 120, CY = 92, R = 58, X = 40, WIDE = 380, LOW = 286, TALL = 82;
  var OLD = "#1D4ED8", NEW = "#B45309", WAY = ["#0F6868", "#7C3AED"];
  var STOPS = [[0, 0], [14, 0], [34, 1], [50, 0.72], [66, 0.86], [86, 0], [100, 0]];
  var FREE = [[258, 128], [300, 96], [266, 66], [312, 142]], AWAY = [236, 22];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>'; }
  function part(s, a, b) { var u = Math.min(1, Math.max(0, (s - a) / (b - a))); return (1 - Math.cos(Math.PI * u)) / 2; }
  function height(s) {
    for (var k = 1; k < STOPS.length; k++) if (s <= STOPS[k][0]) return STOPS[k - 1][1] + (STOPS[k][1] - STOPS[k - 1][1]) * part(s, STOPS[k - 1][0], STOPS[k][0]);
    return 0;
  }
  function seat(j, n) { var a = 2 * Math.PI * j / n - Math.PI / 2; return [CX + R * Math.cos(a), CY + R * Math.sin(a)]; }
  function mix(p, q, u) { return [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u]; }
  function bond(p) { var d = Math.hypot(p[0] - CX, p[1] - CY), u = (p[0] - CX) / d, w = (p[1] - CY) / d; return line("axis", CX + 22 * u, CY + 22 * w, p[0] - 13 * u, p[1] - 13 * w); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mid = v.s > 34 && v.s < 66;
      return {
        near: mid ? (v.way === 1 ? 5 : 7) : 6, energy: height(v.s), rate: v.way === 1 ? 1 : v.c,
        say: v.s <= 14 ? "start" : v.s <= 34 ? (v.way === 1 ? "up5" : "up7") : mid ? (v.way === 1 ? "five" : "seven") : "end",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hue = WAY[v.way - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, u, w, d = "", olds = [], fresh, gone;
      if (v.way === 1) {
        u = part(v.s, 14, 50); w = part(v.s, 50, 86);
        for (j = 0; j < 6; j++) if (j !== 1) olds.push(seat(j, 6));
        gone = mix(seat(1, 6), AWAY, u); fresh = mix(FREE[0], seat(1, 6), w);
        if (v.s <= 34) out.push(bond(gone));
        if (v.s >= 66) out.push(bond(fresh));
        if (v.s > 34 && v.s < 66) out.push('<circle cx="' + seat(1, 6)[0].toFixed(1) + '" cy="' + seat(1, 6)[1].toFixed(1) + '" r="13" fill="none" stroke="#8A94A3" stroke-width="1.6" stroke-dasharray="3 3"/>');
      } else {
        u = part(v.s, 14, 50); w = part(v.s, 50, 86);
        for (j = 0; j < 7; j++) if (j !== 1 && j !== 2) olds.push(mix(mix(seat(j < 2 ? j : j - 1, 6), seat(j, 7), u), seat(j < 2 ? j : j - 1, 6), w));
        gone = mix(mix(seat(1, 6), seat(1, 7), u), AWAY, w); fresh = mix(mix(FREE[0], seat(2, 7), u), seat(1, 6), w);
        if (v.s < 66) out.push(bond(gone));
        if (v.s > 34) out.push(bond(fresh));
      }
      olds.forEach(function (p) { out.push(bond(p)); });
      olds.concat([gone]).forEach(function (p) { out.push('<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="13" ' + ink("fill", OLD) + "/>"); });
      [fresh].concat(FREE.slice(1, v.c)).forEach(function (p) { out.push('<rect x="' + (p[0] - 12).toFixed(1) + '" y="' + (p[1] - 12).toFixed(1) + '" width="24" height="24" rx="3" ' + ink("fill", NEW) + "/>"); });
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="21" fill="#CBD5E1" stroke="#475569"/>', '<text x="' + CX + '" y="' + (CY + 5) + '" text-anchor="middle" font-size="15" fill="#1F2328">M</text>');
      // The rate as a bar with four steps.
      for (j = 0; j < 4; j++) out.push('<rect x="384" y="' + (124 - 24 * j) + '" width="30" height="22" rx="2" ' + (j < m.rate ? ink("fill", hue) : 'fill="none" stroke="#8A94A3"') + "/>");
      out.push(text("num", 399, 166, vi ? "tốc độ" : "rate"));
      // The way over the two passes.
      for (j = 0; j <= 100; j++) d += (j ? "L" : "M") + (X + WIDE * j / 100).toFixed(1) + " " + (LOW - TALL * height(j)).toFixed(1);
      out.push('<path d="' + d + '" fill="none" stroke-width="2.5" ' + ink("stroke", hue) + "/>");
      out.push('<circle cx="' + (X + WIDE * v.s / 100).toFixed(1) + '" cy="' + (LOW - TALL * m.energy).toFixed(1) + '" r="7" ' + ink("fill", hue) + "/>");
      out.push(text("num", X, 190, vi ? "năng lượng" : "energy", "start"), text("num", X + 20, LOW + 18, vi ? "sáu" : "six"), text("num", X + WIDE - 20, LOW + 18, vi ? "sáu" : "six"));
      out.push(text("num", X + WIDE / 2, LOW - TALL * 0.72 + 24, v.way === 1 ? (vi ? "năm" : "five") : (vi ? "bảy" : "seven")));
      return out.join("");
    },
  };
})());
