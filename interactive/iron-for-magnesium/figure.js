/* E4, chapter 3: iron takes the seats of magnesium in olivine. See figure.yaml. */
chbFigure("iron-for-magnesium", (function () {
  var W = 440, H = 270, MG = "#A3BF7A", FE = "#B45309", IRON = [0, 10, 29, 46, 100], PM = [211.2, 211.9, 213.0, 214.1, 216.9];
  // the order in which the seats change, drawn by chance once
  var ORDER = [17, 4, 30, 23, 11, 38, 0, 26, 9, 33, 14, 21, 6, 36, 28, 2, 19, 12, 31, 25, 7, 39, 16, 34, 1, 22, 10, 29, 5, 37, 18, 27, 13, 32, 3, 24, 8, 35, 15, 20];
  function distance(x) {
    var i = 0;
    while (i < 3 && x > IRON[i + 1]) i++;
    return PM[i] + (PM[i + 1] - PM[i]) * (x - IRON[i]) / (IRON[i + 1] - IRON[i]);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { fo: 100 - v.iron, seats: Math.round(0.4 * v.iron), distance: distance(v.iron), say: v.iron === 0 ? "pure" : v.iron === 100 ? "iron" : v.iron <= 25 ? "common" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, y, fe;
      function word(px, py, s, anchor) { return '<text class="lab" x="' + t.f2(px) + '" y="' + t.f2(py) + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>"; }
      for (i = 0; i < 40; i++) {
        x = 22 + 25 * (i % 8); y = 24 + 45 * Math.floor(i / 8); fe = ORDER.indexOf(i) < m.seats;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="' + (fe ? 11.3 : 10.4) + '" fill="' + (fe ? FE : MG) + '" stroke="#1a1a1a" stroke-width="0.9"/>');
        if (i % 2 === 0) out.push('<circle cx="' + (x + 12.5) + '" cy="' + (y + 22.5) + '" r="3.6" style="fill:var(--ink, #1a1a1a)"/>');
      }
      [[16, MG, "Mg", 9], [74, FE, "Fe", 9.8]].forEach(function (d) { out.push('<circle cx="' + d[0] + '" cy="255" r="' + d[3] + '" fill="' + d[1] + '" stroke="#1a1a1a" stroke-width="0.9"/>' + word(d[0] + 14, 259, d[2])); });
      out.push('<circle cx="132" cy="255" r="3.6" style="fill:var(--ink, #1a1a1a)"/>' + word(141, 259, "Si"));
      function X(u) { return 272 + 1.45 * u; }
      function Y(d) { return 215 - 26 * (d - 210); }
      var ink = 'style="stroke:var(--ink, #1a1a1a)" stroke-width="1.1"';
      out.push('<line x1="272" y1="215" x2="426" y2="215" ' + ink + '/><line x1="272" y1="215" x2="272" y2="26" ' + ink + "/>");
      [210, 212, 214, 216].forEach(function (d) { out.push('<line x1="268" y1="' + Y(d) + '" x2="272" y2="' + Y(d) + '" ' + ink + "/>" + word(265, Y(d) + 4, d, "end")); });
      [0, 50, 100].forEach(function (u) { out.push('<line x1="' + X(u) + '" y1="215" x2="' + X(u) + '" y2="219" ' + ink + "/>" + word(X(u), 233, u, "middle")); });
      out.push(word(246, 16, vi ? "khoảng cách, pm" : "distance, pm"), word(344, 252, vi ? "phần trăm sắt" : "percent iron", "middle"));
      out.push('<polyline points="' + IRON.map(function (u, k) { return t.f2(X(u)) + "," + t.f2(Y(PM[k])); }).join(" ") + '" fill="none" stroke="#6B7280" stroke-width="1.2" stroke-dasharray="4 3"/>');
      IRON.forEach(function (u, k) { out.push('<circle cx="' + t.f2(X(u)) + '" cy="' + t.f2(Y(PM[k])) + '" r="3.6" style="fill:var(--ink, #1a1a1a)"/>'); });
      out.push('<circle cx="' + t.f2(X(v.iron)) + '" cy="' + t.f2(Y(m.distance)) + '" r="7.5" fill="none" stroke="' + FE + '" stroke-width="2.4"/>');
      out.push('<circle cx="318" cy="198" r="3.6" style="fill:var(--ink, #1a1a1a)"/>' + word(327, 202, vi ? "đã đo" : "measured"));
      return out.join("");
    }
  };
})());
