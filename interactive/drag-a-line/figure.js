/* F3, chapter 5: three lines of the budget of the density, and the total. The steps of the display (0.08 percent) and the
   temperature (0.04 percent) stay as they are. The still picture is figs/F3/f3-05-drag-a-line.py. */
chbFigure("drag-a-line", (function () {
  var W = 400, H = 214, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C", X0 = 84, UNIT = 45, REST = 0.08 * 0.08 + 0.04 * 0.04;
  var ROWS = [
    { key: "marks", en: "marks", vi: "các vạch", old: 2.31 },
    { key: "scale", en: "scale", vi: "cân", old: 1.15 },
    { key: "hand", en: "hand", vi: "tay", old: 0.43 },
    { key: "total", en: "together", vi: "tất cả", old: 2.62 },
  ];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = v.marks * v.marks + v.scale * v.scale + v.hand * v.hand + REST, top = Math.max(v.marks, v.scale, v.hand), n = 0, say = "none";
      ["marks", "scale", "hand"].forEach(function (k) { if (top - v[k] < 0.005) { n += 1; say = k; } });
      if (n > 1) say = "tie";
      return { total: Math.sqrt(sum), share: 100 * top * top / sum, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", top = Math.max(v.marks, v.scale, v.hand);
      [0, 1, 2, 3, 4, 5, 6].forEach(function (k) {
        out.push('<line class="grid" x1="' + (X0 + UNIT * k) + '" y1="14" x2="' + (X0 + UNIT * k) + '" y2="178"/>');
        out.push('<text class="num" x="' + (X0 + UNIT * k) + '" y="192" text-anchor="middle">' + t.num(k, 0) + "</text>");
      });
      out.push('<text class="lab" x="' + (X0 + 6 * UNIT) + '" y="208" text-anchor="end">' + (vi ? "phần trăm của khối lượng riêng" : "percent of the density") + "</text>");
      ROWS.forEach(function (r, i) {
        var u = r.key === "total" ? m.total : v[r.key], y = 20 + 38 * i + (i === 3 ? 10 : 0);
        var c = r.key === "total" ? SPREAD : top - u < 0.005 ? MEAN : READ;
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (UNIT * u).toFixed(2) + '" height="24" style="' + ink("fill", c) + '" fill-opacity="' + (i === 3 ? 1 : 0.55) + '"/>');
        out.push('<rect fill="none" x="' + X0 + '" y="' + y + '" width="' + (UNIT * r.old).toFixed(2) + '" height="24" style="' + ink("stroke", c) + '" stroke-dasharray="2 3"/>');
        out.push('<text class="lab" x="' + (X0 - 8) + '" y="' + (y + 16) + '" text-anchor="end">' + (vi ? r.vi : r.en) + "</text>");
        out.push('<text class="lab" x="' + (X0 + UNIT * Math.max(u, r.old) + 6).toFixed(1) + '" y="' + (y + 16) + '" text-anchor="start" style="' + ink("fill", c) + '">' + t.num(u, 2) + "</text>");
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="14" x2="' + X0 + '" y2="178"/>');
      return out.join("");
    },
  };
})());
