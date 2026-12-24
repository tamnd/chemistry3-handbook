/* F6, chapter 2: the density of a ring of gold with silver or with copper, against the share of gold. */
chbFigure("ring-slider", (function () {
  var W = 440, H = 260, LEFT = 44, RIGHT = 424, TOP = 34, FOOT = 208, LOW = 8, HIGH = 20, GOLD = 19.3, OTHER = [10.5, 8.93];

  function density(w, rho) { return 1 / (w / GOLD + (1 - w) / rho); }
  function px(w) { return LEFT + (RIGHT - LEFT) * w; }
  function py(d) { return FOOT - (FOOT - TOP) * (d - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.share / 100, k = Math.round(v.other) - 1, rho = density(w, OTHER[k]), twin = (1 / OTHER[1 - k] - 1 / rho) / (1 / OTHER[1 - k] - 1 / GOLD);
      var out = { rho: rho, water: 10 / rho, twin: 100 * twin };
      out.say = w === 1 ? "pure" : w === 0 ? "none" : twin < 0 ? "alone" : k === 0 ? "copper" : "silver";
      if (twin < 0) out.twin = 0;
      return out;
    },
    draw: function (v, m, t) {
      var k = Math.round(v.other) - 1, w = v.share / 100, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j, d, y;
      for (i = 8; i <= 20; i += 2) {
        y = t.f2(py(i));
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + y + '" x2="' + RIGHT + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 100; i += 25) out.push('<text class="num" x="' + t.f2(px(i / 100)) + '" y="' + (FOOT + 17) + '" text-anchor="' + (i === 100 ? "end" : "middle") + '">' + i + "</text>");
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "khối lượng riêng, g/cm³" : "density in g/cm³") + "</text>");
      out.push('<text class="lab" x="' + ((LEFT + RIGHT) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "vàng, phần trăm khối lượng" : "gold, percent of the mass") + "</text>");
      for (j = 0; j < 2; j += 1) {
        d = [];
        for (i = 0; i <= 50; i += 1) d.push((i ? "L" : "M") + t.f2(px(i / 50)) + " " + t.f2(py(density(i / 50, OTHER[j]))));
        out.push('<path class="' + (j === k ? "path" : "ref") + '" fill="none" d="' + d.join("") + '"/>');
      }
      out.push('<text class="lab" x="' + (LEFT + 8) + '" y="' + t.f2(py(12.4)) + '" text-anchor="start">' + (vi ? "với bạc" : "with silver") + "</text>");
      out.push('<text class="lab" x="' + t.f2(px(0.3)) + '" y="' + t.f2(py(8.6)) + '" text-anchor="start">' + (vi ? "với đồng" : "with copper") + "</text>");
      y = t.f2(py(m.rho));
      out.push('<line class="ref" x1="' + LEFT + '" y1="' + y + '" x2="' + RIGHT + '" y2="' + y + '"/>');
      out.push('<line class="ref" x1="' + t.f2(px(w)) + '" y1="' + FOOT + '" x2="' + t.f2(px(w)) + '" y2="' + y + '"/>');
      out.push('<circle class="dot" r="5.5" cx="' + t.f2(px(w)) + '" cy="' + y + '"/>');
      return out.join("");
    },
  };
})());
