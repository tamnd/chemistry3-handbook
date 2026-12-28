/* M3, chapter 2: ten windows into one spoon, each ten times as narrow as the one before it, and the way between two of them. See figure.yaml. */
chbFigure("spo-into-a-spoon", (function () {
  var W = 440, H = 300, S = 236, X = 10, Y = 34, LINE = "#374151", GREY = "#6B7280", WARM = "#B45309", CEMENT = "#FDE9C8", RED = "#B91C1C";
  var SHADES = ["#D7DBE0", "#C3C9D1", "#E6E8EB", "#B3BAC4", "#CDD2D9", "#DEE1E5", "#BBC2CB"];
  // the lower left corner of the next window, in parts of the width
  var NEXT = [[0, 0.45], [0.6, 0.42], [0.62, 0.3], [0.613, 0.309], [0.8, 0.52], [0.44, 0.4], [0.37, 0.767], [0.15, 0.55], [0.3115, 0.5985], [0.45, 0.45]];
  var WIDTH = ["10 cm", "1 cm", "1 mm", "0.1 mm", "10 µm", "1 µm", "100 nm", "10 nm", "1 nm", "0.1 nm"];
  var NAME = {
    en: ["the spoon", "its edge", "scratches", "a net of lines", "three grains meet", "a small guest", "part of the guest", "rows of atoms", "some cells", "inside one atom"],
    vi: ["cái thìa", "mép thìa", "vết xước", "một lưới đường mảnh", "ba hạt gặp nhau", "một vị khách nhỏ", "một phần vị khách", "các hàng nguyên tử", "vài ô mạng", "trong một nguyên tử"],
  };
  var NET = [
    [[0.3398, 1], [0.1235, 1], [0.1886, 0.8288], [0.2717, 0.7965], [0.2721, 0.7967]],
    [[0.1886, 0.8288], [0, 0.7767], [0, 0.6254], [0.2372, 0.5999], [0.2717, 0.7965]],
    [[0.1339, 0.1622], [0.1903, 0.3207], [0.1315, 0.3814], [0, 0.3917], [0, 0.1205]],
    [[1, 0.1348], [1, 0.4085], [0.9491, 0.3952], [0.9179, 0.3399], [0.9171, 0.1456]],
    [[0.6632, 0.3589], [0.7869, 0.4879], [0.7526, 0.5606], [0.6353, 0.5998], [0.5678, 0.5841], [0.5328, 0.3997]],
    [[0.5039, 0.6185], [0.3294, 0.5387], [0.3615, 0.4553], [0.5144, 0.3876], [0.5328, 0.3997], [0.5678, 0.5841]],
    [[0.5429, 1], [0.3398, 1], [0.2721, 0.7967], [0.4514, 0.774], [0.5619, 0.8833]],
    [[0.2792, 0], [0.6415, 0], [0.638, 0.0167], [0.4572, 0.2331], [0.3481, 0.2395], [0.2621, 0.0819]],
    [[0.3294, 0.5387], [0.5039, 0.6185], [0.4514, 0.774], [0.2721, 0.7967], [0.2717, 0.7965], [0.2372, 0.5999], [0.2497, 0.5757]],
    [[1, 0.4085], [1, 0.6465], [0.8525, 0.6994], [0.7526, 0.5606], [0.7869, 0.4879], [0.9491, 0.3952]],
    [[0, 0], [0.2792, 0], [0.2621, 0.0819], [0.1339, 0.1622], [0, 0.1205]],
    [[0.6353, 0.5998], [0.667, 0.8247], [0.5619, 0.8833], [0.4514, 0.774], [0.5039, 0.6185], [0.5678, 0.5841]],
    [[0.939, 1], [0.5429, 1], [0.5619, 0.8833], [0.667, 0.8247], [0.8227, 0.8395]],
    [[0.1886, 0.8288], [0.1235, 1], [0, 1], [0, 0.7767]],
    [[0.2864, 0.3031], [0.3615, 0.4553], [0.3294, 0.5387], [0.2497, 0.5757], [0.1315, 0.3814], [0.1903, 0.3207]],
    [[0.704, 0.2239], [0.9179, 0.3399], [0.9491, 0.3952], [0.7869, 0.4879], [0.6632, 0.3589]],
    [[0.638, 0.0167], [0.704, 0.2239], [0.6632, 0.3589], [0.5328, 0.3997], [0.5144, 0.3876], [0.4572, 0.2331]],
    [[0.2372, 0.5999], [0, 0.6254], [0, 0.3917], [0.1315, 0.3814], [0.2497, 0.5757]],
    [[0.7688, 0], [1, 0], [1, 0.1348], [0.9171, 0.1456]],
    [[0.6415, 0], [0.7688, 0], [0.9171, 0.1456], [0.9179, 0.3399], [0.704, 0.2239], [0.638, 0.0167]],
    [[1, 0.6465], [1, 1], [0.939, 1], [0.8227, 0.8395], [0.8525, 0.6994]],
    [[0.4572, 0.2331], [0.5144, 0.3876], [0.3615, 0.4553], [0.2864, 0.3031], [0.3481, 0.2395]],
    [[0.1903, 0.3207], [0.1339, 0.1622], [0.2621, 0.0819], [0.3481, 0.2395], [0.2864, 0.3031]],
    [[0.667, 0.8247], [0.6353, 0.5998], [0.7526, 0.5606], [0.8525, 0.6994], [0.8227, 0.8395]]];

  function width(v) {                                     // in words, for any place between two windows
    var unit = v >= 9.995e-3 ? [1e-2, "cm"] : v >= 0.9995e-4 ? [1e-3, "mm"] : v >= 0.9995e-6 ? [1e-6, "µm"] : [1e-9, "nm"];
    return [v / unit[0], unit[1]];
  }

  function picture(k, put, t) {                           // window k; put gives a place on the page from parts of the window
    var out = [], thin = ' vector-effect="non-scaling-stroke"';
    function shape(pts, fill, line, w) {
      var d = pts.map(function (p, i) { var q = put(p[0], p[1]); return (i ? "L" : "M") + t.f2(q[0]) + " " + t.f2(q[1]); }).join("");
      out.push('<path d="' + d + 'Z" fill="' + fill + '"' + (line ? ' stroke="' + line + '" stroke-width="' + w + '"' : "") + thin + "/>");
    }
    function ball(x, y, r, fill, line, w) {
      var p = put(x, y), q = put(x + r, y);
      out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + t.f2(q[0] - p[0]) + '" fill="' + fill + '"' + (line ? ' stroke="' + line + '" stroke-width="' + w + '"' : "") + "/>");
    }
    function seg(a, b, line, w) {
      var p = put(a[0], a[1]), q = put(b[0], b[1]);
      out.push('<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '" stroke="' + line + '" stroke-width="' + w + '"/>');
    }
    var BOX = [[0, 0], [1, 0], [1, 1], [0, 1]], up = [], down = [], i, j, u, h, x, y;
    if (k === 0) {
      shape(BOX, "#ffffff");
      for (i = 0; i <= 120; i++) {
        u = i < 60 ? 1.7 - 1.7 * Math.cos(Math.PI * i / 60) : 3.4 + 6.6 * Math.sin(Math.PI * (i - 60) / 120);
        h = u < 3.4 ? 1.12 * Math.sqrt(Math.max(0, 1 - Math.pow((u - 1.7) / 1.72, 2))) + 0.16 * Math.max(0, u - 2.4)
          : Math.max(0.17 + 0.2 * Math.exp(-(u - 3.4) * 2.2), 0.17 + 0.23 * Math.max(0, (u - 5) / 4.4)) * Math.sqrt(Math.max(0, 1 - Math.pow(Math.max(0, (u - 9.5) / 0.5), 2)));
        up.push([0.03 + 0.094 * u, 0.5 + 0.094 * h]);
        down.unshift([0.03 + 0.094 * u, 0.5 - 0.094 * h]);
      }
      shape(up.concat(down), "#C9CED6", LINE, 1.4);
    } else if (k === 1) {
      shape(BOX, "#ffffff");
      ball(0.99, 0.5, 0.69, "#C9CED6", LINE, 1.6);
      ball(1.12, 0.5, 0.69, "#D7DBE0");
    } else if (k === 2) {
      shape(BOX, "#D7DBE0");
      [[-0.1, 0.3, 1.1, 0.62, 1.6], [0.1, 1.05, 0.72, -0.05, 1.1], [-0.1, 0.74, 0.6, 0.9, 0.9], [0.35, 0.05, 1.1, 0.24, 0.9], [0.55, 1.1, 1.1, 0.72, 1.2], [-0.1, 0.12, 0.3, 0.02, 0.9]].forEach(function (s) {
        seg([s[0], s[1]], [s[2], s[3]], LINE, s[4]);
      });
    } else if (k === 3) {
      NET.forEach(function (p, i) { shape(p, SHADES[i % 7], LINE, 1.2); });
    } else if (k === 4) {
      NET.forEach(function (p, i) {
        shape(p.map(function (q) { return [10 * (q[0] - NEXT[3][0]), 10 * (q[1] - NEXT[3][1])]; }), SHADES[i % 7], LINE, 1.6);
      });
      [[0.8, 0.3, 0.012], [0.2, 0.75, 0.015], [0.855, 0.565, 0.0075], [0.15, 0.2, 0.012]].forEach(function (g) { ball(g[0], g[1], g[2], CEMENT, WARM, 0.9); });
    } else if (k === 5) {
      shape(BOX, SHADES[2]);
      ball(0.55, 0.45, 0.075, CEMENT, WARM, 1.5);
    } else if (k === 6) {
      shape(BOX, SHADES[2]);
      ball(1.1, 0.5, 0.75, CEMENT, WARM, 2);
    } else if (k === 7) {                                 // the border of the guest runs through the middle, iron lies on the upper left
      var n = [-0.906, 0.423], a = [0.5 - 2 * n[1], 0.5 + 2 * n[0]], b = [0.5 + 2 * n[1], 0.5 - 2 * n[0]];
      shape(BOX, SHADES[2]);
      shape([a, b, [b[0] - 3 * n[0], b[1] - 3 * n[1]], [a[0] - 3 * n[0], a[1] - 3 * n[1]]], CEMENT);
      for (j = -18; j <= 18; j++) {                       // a row of iron ends just before the border
        y = 0.5 + 0.0287 * j;
        x = 0.5 + (0.012 - (y - 0.5) * n[1]) / n[0];
        if (y > 0 && y < 1 && x > 0) seg([0, y], [Math.min(1, x), y], GREY, 0.8);
      }
      for (j = -40; j <= 40; j++) {
        var c = Math.cos(-52 * Math.PI / 180), s = Math.sin(-52 * Math.PI / 180), p0 = [0.5 - 0.034 * j * s, 0.5 + 0.034 * j * c];
        var e = (-0.012 - (p0[0] - 0.5) * n[0] - (p0[1] - 0.5) * n[1]) / (c * n[0] + s * n[1]);
        seg([p0[0] + e * c, p0[1] + e * s], [p0[0] + (e + 3) * c, p0[1] + (e + 3) * s], WARM, 0.8);
      }
      seg(a, b, LINE, 1.6);
    } else if (k === 8) {
      shape(BOX, "#ffffff");
      [1, 0].forEach(function (deep) {
        for (i = -1; i < 5; i++) {
          for (j = -1; j < 5; j++) ball(0.0745 + 0.287 * (i + deep / 2), 0.0745 + 0.287 * (j + deep / 2), 0.124, deep ? "#E1E4E9" : "#AEB6C1", GREY, 1);
        }
      });
    } else {
      shape(BOX, "#E3E6EA");
      for (i = 12; i > 0; i--) ball(0.5, 0.5, 0.075 * i, "rgb(" + (128 + 8 * i) + "," + (134 + 8 * i) + "," + (144 + 7 * i) + ")");
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = Math.pow(10, -1 - v.steps);
      return { power: -1 - v.steps, atoms: Math.log10(w / 0.25e-9), say: v.steps < 2.5 ? "part" : v.steps < 7.5 ? "middle" : "cell" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k = Math.min(9, Math.floor(v.steps + 1e-9)), f = v.steps - k, big = Math.pow(10, f), n = NEXT[k], c = [n[0] / 0.9, n[1] / 0.9], i, y;
      if (f < 1e-6) f = 0;
      function put(x, y) { return [X + S * (c[0] + big * (x - c[0])), Y + S * (1 - c[1] - big * (y - c[1]))]; }
      function next(x, y) { return put(n[0] + 0.1 * x, n[1] + 0.1 * y); }
      var a = put(n[0], n[1] + 0.1), side = 0.1 * big * S, now = width(Math.pow(10, -1 - v.steps));
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<clipPath id="spo-window"><rect x="' + X + '" y="' + Y + '" width="' + S + '" height="' + S + '"/></clipPath>');
      out.push('<clipPath id="spo-next"><rect x="' + t.f2(a[0]) + '" y="' + t.f2(a[1]) + '" width="' + t.f2(side) + '" height="' + t.f2(side) + '"/></clipPath>');
      out.push('<g clip-path="url(#spo-window)">' + picture(k, put, t));
      if (k < 9) {
        if (f > 0) out.push('<g clip-path="url(#spo-next)" opacity="' + t.f2(Math.min(1, 1.6 * f)) + '">' + picture(k + 1, next, t) + "</g>");
        out.push('<rect x="' + t.f2(a[0]) + '" y="' + t.f2(a[1]) + '" width="' + t.f2(side) + '" height="' + t.f2(side) + '" fill="none" stroke="' + RED + '" stroke-width="2"/>');
      }
      out.push("</g>");
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + S + '" height="' + S + '" fill="none" stroke="' + LINE + '" stroke-width="2"/>');
      out.push('<text class="lab" x="' + (X + S / 2) + '" y="22" text-anchor="middle">' + (vi ? "ô cửa rộng " : "the window is ") + t.num(now[0], now[0] < 9.95 && f > 0 ? 1 : now[0] < 0.95 ? 1 : 0) + " " + now[1] + (vi ? "" : " wide") + "</text>");
      for (i = 0; i < 10; i++) {                          // the ten windows as a list, with the place where we are
        y = Y + 12 + 23.6 * i;
        if (i > 2 && i < 8) out.push('<rect x="276" y="' + t.f2(y - 11) + '" width="4" height="23.6" fill="' + GREY + '"/>');
        out.push('<text class="num" x="322" y="' + t.f2(y + 4) + '" text-anchor="end">' + WIDTH[i].replace(".", vi ? "," : ".") + "</text>");
        out.push('<text class="' + (i === Math.round(v.steps) ? "lab" : "num") + '" x="328" y="' + t.f2(y + 4) + '" text-anchor="start">' + NAME[vi ? "vi" : "en"][i] + "</text>");
      }
      y = Y + 12 + 23.6 * v.steps;
      out.push('<path d="M262 ' + t.f2(y - 6) + "L272 " + t.f2(y) + "L262 " + t.f2(y + 6) + 'Z" fill="' + RED + '"/>');
      out.push('<text class="num" x="276" y="' + (Y + S + 18) + '" text-anchor="start">' + (vi ? "vạch xám: vi cấu trúc" : "grey bar: the microstructure") + "</text>");
      return out.join("");
    },
  };
})());
