/* M3, chapter 1: process, structure, property and performance of two sets of bars from one melt. See figure.yaml. */
chbFigure("four-corners", (function () {
  var W = 440, H = 300, KSI = 6.894757293168, LINE = "#4B5563", PICK = "#B45309";
  var DATA = [[113, 130], [197, 207]], NAMES = ["process", "structure", "property", "performance"];
  var BOX = [[150, 232, 140, 52], [8, 110, 140, 82], [292, 110, 140, 82], [150, 18, 140, 52]];
  var WAY = [[146, 250, 92, 200], [156, 151, 284, 151], [350, 102, 296, 52]];
  var EN = ["process", "structure", "property", "performance"], VI = ["quá trình", "cấu trúc", "tính chất", "công dụng"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = DATA[v.bar - 1], y = d[0] * KSI;
      return { yield: y, strength: d[1] * KSI, mass: y * 100 / 9.81 / 1000, say: NAMES[v.corner - 1] + v.bar };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], hard = v.bar === 2, k, b, on, i, j, x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<path d="M220 44L78 151L220 258L362 151Z" fill="none" stroke="' + LINE + '" stroke-opacity="0.35"/>');
      for (k = 0; k < 4; k++) {
        b = BOX[k];
        on = v.corner === k + 1;
        out.push('<rect class="bg" x="' + b[0] + '" y="' + b[1] + '" width="' + b[2] + '" height="' + b[3] + '" rx="7"/>');
        out.push('<rect x="' + b[0] + '" y="' + b[1] + '" width="' + b[2] + '" height="' + b[3] + '" rx="7" fill="' + (on ? PICK : LINE) + '" fill-opacity="' + (on ? 0.16 : 0.06) + '" stroke="' + (on ? PICK : LINE) + '" stroke-width="' + (on ? 2.6 : 1) + '"/>');
        out.push('<text class="lab" x="' + (b[0] + 70) + '" y="' + (b[1] + 17) + '" text-anchor="middle">' + (k + 1) + "  " + (vi ? VI : EN)[k] + "</text>");
        if (k < 3) {
          x = WAY[k];
          on = v.corner > k + 1;
          var a = Math.atan2(x[3] - x[1], x[2] - x[0]), c = on ? PICK : LINE;
          out.push('<line x1="' + x[0] + '" y1="' + x[1] + '" x2="' + x[2] + '" y2="' + x[3] + '" stroke="' + c + '" stroke-width="' + (on ? 4 : 1.2) + '" stroke-opacity="' + (on ? 1 : 0.5) + '"/>');
          out.push('<path fill="' + c + '" d="M' + t.f2(x[2] + 5 * Math.cos(a)) + " " + t.f2(x[3] + 5 * Math.sin(a)) + "L" + t.f2(x[2] - 8 * Math.cos(a - 0.5)) + " " + t.f2(x[3] - 8 * Math.sin(a - 0.5)) + "L" + t.f2(x[2] - 8 * Math.cos(a + 0.5)) + " " + t.f2(x[3] - 8 * Math.sin(a + 0.5)) + 'Z"/>');
        }
      }
      out.push('<text class="num" x="220" y="270" text-anchor="middle">' + (hard ? (vi ? "nhiệt luyện cho cứng" : "treated to be hard") : (vi ? "nhiệt luyện cho mềm" : "treated to be soft")) + "</text>");
      /* The structure: the same dark area, 24 small grains or 6 grains with twice the radius. */
      for (i = 0; i < (hard ? 8 : 4); i++) for (j = 0; j < (hard ? 3 : 2); j++) {
        if (!hard && (i + j) % 2 === 0 && i === 0) continue;
        if (!hard && (i + j) % 2 === 0 && i === 3) continue;
        x = hard ? 20 + 15.5 * i + 5 * (j % 2) : 28 + 32 * i;
        y = hard ? 141 + 17 * j + 3 * (i % 2) : 146 + 28 * j;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="' + (hard ? 3.5 : 7) + '" fill="#4B5563" stroke="#4B5563"/>');
      }
      for (i = 0; i < 2; i++) {
        x = i ? m.strength : m.yield;
        out.push('<rect x="300" y="' + (135 + 26 * i) + '" width="' + t.f2(124 * x / 1500) + '" height="20" fill="' + LINE + '" fill-opacity="' + (i ? 0.3 : 0.5) + '" stroke="' + LINE + '"/>');
        out.push('<text class="num" x="304" y="' + (149 + 26 * i) + '">' + t.num(x, 0) + " MPa</text>");
      }
      out.push('<text class="num" x="220" y="57" text-anchor="middle">1 cm²: ' + t.num(m.mass, 1) + " t</text>");
      return out.join("");
    },
  };
})());
