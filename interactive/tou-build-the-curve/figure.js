/* M3, chapter 4: one bar of steel 4130 and its curve, reading by reading. The numbers are measured (data/M3/tensile-class-bars). See figure.yaml. */
chbFigure("tou-build-the-curve", (function () {
  var W = 440, H = 320, AREA = 43.2, GAUGE = 50, TOP = 24, STEEL = "#4B5563", PULL = "#1D4ED8", CRACK = "#B91C1C";
  /* load in newtons and reading of the gauge in millimetres */
  var DATA = [
    [0, 0], [3639, 0.0251], [6758, 0.0499], [9706, 0.0751], [12280, 0.1002], [13998, 0.1242], [15043, 0.1616], [15638, 0.2110], [16236, 0.2998], [16687,
    0.4023], [17028, 0.5013], [17735, 0.7694], [18198, 0.9891], [19013, 1.4974], [19610, 2.0280], [20005, 2.5146], [20308, 3.0160], [20512, 3.4695],
    [20688, 4.0020], [20800, 4.4878], [20888, 4.9929], [20946, 5.5149], [20977, 5.9807], [20993, 6.4621], [21002, 7.3285], [20974, 7.9676], [20954,
    8.4662], [20924, 9.0024], [20890, 9.4661], [20851, 9.9689], [20803, 10.5221], [20757, 10.9775], [20698, 11.4748], [20619, 12.0165], [20555, 12.4033],
    [20421, 13.0172], [20305, 13.4429], [20073, 14.0959], [19872, 14.5383], [19642, 14.9819], [19370, 15.4314], [18864, 16.1131], [18451, 16.5724],
    [17941, 17.0388], [17319, 17.5121], [15599, 18.1836]
  ];
  function px(e) { return 150 + 270 * e / 40; }
  function py(s) { return 270 - 220 * s / 500; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = DATA[v.reading], e = 100 * p[1] / GAUGE, s = p[0] / AREA;
      return {
        stress: s, strain: e, load: p[0] / 1000, mark: GAUGE + p[1],
        say: v.reading === DATA.length - 1 ? "broken" : v.reading > TOP ? "neck" : e > 0.6 ? "harder" : e > 0.21 ? "bend" : "spring",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k = v.reading, last = k === DATA.length - 1, i, y, d = "", long = 170 * (1 + m.strain / 100);
      var even = 17 / Math.sqrt(1 + Math.min(m.strain, 100 * DATA[TOP][1] / GAUGE) / 100);
      var share = k <= TOP ? 0 : (k - TOP) / (DATA.length - 1 - TOP), neck = even - share * (even - 17 * 0.829), mid = 40 + long / 2, gap = last ? 4 : 0;
      function half(sign) {
        var a = [], b = [], w;
        for (i = 0; i <= 14; i++) {
          y = i / 14 * (long / 2 - gap);
          w = even - (even - neck) * Math.exp(-y * y / 500);
          a.push(t.f2(60 + w) + " " + t.f2(mid + sign * (gap + y)));
          b.push(t.f2(60 - w) + " " + t.f2(mid + sign * (gap + y)));
        }
        return [a, b];
      }
      var up = half(-1), down = half(1), shape;
      shape = last ? "M" + up[0].concat(up[1].slice().reverse()).join("L") + "ZM" + down[0].concat(down[1].slice().reverse()).join("L") + "Z"
        : "M" + up[0].slice().reverse().concat(down[0], down[1].slice().reverse(), up[1]).join("L") + "Z";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<path fill="' + STEEL + '" fill-opacity="0.5" stroke="' + STEEL + '" d="' + shape + '"/>');
      out.push('<path stroke="' + PULL + '" stroke-width="2.5" fill="none" d="M60 34V14M55 20L60 13L65 20M60 ' + t.f2(46 + long) + "V" + t.f2(66 + long) + "M55 " + t.f2(60 + long) + "L60 " + t.f2(67 + long) + "L65 " + t.f2(60 + long) + '"/>');
      for (i = 0; i <= 4; i++) {
        out.push('<line class="grid" x1="' + px(10 * i) + '" y1="50" x2="' + px(10 * i) + '" y2="270"/><text class="num" x="' + px(10 * i) + '" y="286" text-anchor="middle">' + 10 * i + "</text>");
      }
      for (i = 0; i <= 5; i++) {
        out.push('<line class="grid" x1="150" y1="' + py(100 * i) + '" x2="420" y2="' + py(100 * i) + '"/><text class="num" x="145" y="' + (py(100 * i) + 4) + '" text-anchor="end">' + 100 * i + "</text>");
      }
      out.push('<path class="axis" d="M150 44V270H426"/>');
      for (i = 0; i <= k; i++) d += (i ? "L" : "M") + t.f2(px(100 * DATA[i][1] / GAUGE)) + " " + t.f2(py(DATA[i][0] / AREA));
      out.push('<path d="' + d + '" fill="none" stroke="' + STEEL + '" stroke-width="2.4"/>');
      for (i = 0; i <= k; i++) out.push('<circle cx="' + t.f2(px(100 * DATA[i][1] / GAUGE)) + '" cy="' + t.f2(py(DATA[i][0] / AREA)) + '" r="2" fill="' + STEEL + '"/>');
      out.push('<circle cx="' + t.f2(px(m.strain)) + '" cy="' + t.f2(py(m.stress)) + '" r="5" fill="' + CRACK + '"/>');
      out.push('<text class="lab" x="150" y="32">' + (vi ? "ứng suất, MPa" : "stress, MPa") + '</text><text class="lab" x="285" y="308" text-anchor="middle">' + (vi ? "biến dạng tương đối, %" : "strain, %") + "</text>");
      return out.join("");
    },
  };
})());
