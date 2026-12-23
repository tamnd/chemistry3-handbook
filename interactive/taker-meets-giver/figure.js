/* I1, chapter 7: boron trifluoride and ammonia come together. See figure.yaml. */
chbFigure("taker-meets-giver", (function () {
  var S = chbSpace, W = 440, H = 320, MARK = "#0F6868", GREY = "#6B7280", PAIR = "#1D4ED8";
  var FILL = { B: "#D9CBA3", F: "#A8D08D", N: "#9DB7E8", H: "#FFFFFF" }, SIZE = { B: 23, F: 21, N: 22, H: 14 };
  // measured: from boron to nitrogen (pm), fold of the fluorines (degrees), in the crystal or not
  var SEEN = [[247.3, 1.5, 0], [201.1, 5.6, 0], [163.8, 15.6, 1], [163, 15.6, 1], [160, 17, 1]];
  // the rule: the fold at a distance, in degrees
  function fold(x) { return Math.asin(Math.pow(10, (158 - x) / 88.2) / 3) * 180 / Math.PI; }
  // places in pm: the links to fluorine grow from 131.8 to 141.5 as the fold grows; ammonia keeps its shape
  function atoms(x) {
    var s = Math.pow(10, (158 - x) / 88.2) / 3, c = Math.sqrt(1 - s * s), bf = 131.8 + 9.7 * 9 * s * s, at = [["B", 0, 0, 0], ["N", 0, x, 0]], i, t;
    for (i = 0; i < 3; i++) { t = (120 * i - 8) * Math.PI / 180; at.push(["F", bf * c * Math.cos(t), -bf * s, bf * c * Math.sin(t)]); }
    for (i = 0; i < 3; i++) { t = (52 + 120 * i) * Math.PI / 180; at.push(["H", 94.7 * Math.cos(t), x + 37.3, 94.7 * Math.sin(t)]); }
    return at;
  }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "num") + '" text-anchor="' + (at || "start") + '" x="' + x + '" y="' + y + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { fold: fold(v.distance), say: v.distance > 255 ? "apart" : v.distance > 180 ? "near" : "joined" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, list = atoms(v.distance), parts = [], o = { turn: 0, tilt: 14, cx: 118, cy: 246, scale: 112 }, vi = t.lang === "vi", i;
      var at = list.map(function (a) { return S.place([a[1] / 200, a[2] / 200, a[3] / 200], o); });
      function radius(i) { return SIZE[list[i][0]] * at[i].f; }
      function stick(i, j, c, w) {
        [[i, j], [j, i]].forEach(function (e) {
          var p = at[e[0]], q = at[e[1]], a = list[e[0]], b = list[e[1]], far = Math.hypot(a[1] - b[1], a[2] - b[2], a[3] - b[3]) / 200 * o.scale, s = 0.92 * radius(e[0]) / far;
          parts.push({ z: (3 * p.z + q.z) / 4, svg: '<line x1="' + f2(p.x + s * (q.x - p.x)) + '" y1="' + f2(p.y + s * (q.y - p.y)) + '" x2="' + f2(p.x + 0.51 * (q.x - p.x)) + '" y2="' + f2(p.y + 0.51 * (q.y - p.y)) + '" style="stroke-width:' + w + ';stroke:' + c + '"/>' });
        });
      }
      for (i = 2; i < 5; i++) stick(0, i, GREY, 6);
      for (i = 5; i < 8; i++) stick(1, i, GREY, 6);
      if (v.distance <= 180) stick(0, 1, MARK, 7);
      at.forEach(function (p, i) {
        var r = radius(i);
        parts.push({ z: p.z + 0.001, svg: '<circle cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' + f2(r) + '" fill="' + FILL[list[i][0]] + '" stroke="#1a1a1a" stroke-width="1"/><text class="symbol" x="' + f2(p.x) + '" y="' + f2(p.y + 0.3 * r) + '" font-size="' + f2(0.85 * r) + '" text-anchor="middle" style="stroke:none;fill:#1a1a1a">' + list[i][0] + "</text>" });
      });
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', S.paint(parts)];
      // the lone pair, between nitrogen and boron
      if (v.distance > 180) [-6, 6].forEach(function (d) { out.push('<circle cx="' + f2(at[1].x + d) + '" cy="' + f2(at[1].y + radius(1) + 11) + '" r="3.8" style="stroke:none;fill:' + PAIR + '"/>'); });
      // the fold over the distance
      var X0 = 272, X1 = 428, Y0 = 42, Y1 = 246, line = [], x;
      function X(d) { return X0 + (X1 - X0) * (d - 155) / 135; }
      function Y(a) { return Y1 - (Y1 - Y0) * a / 20; }
      for (i = 0; i <= 20; i += 5) out.push('<line class="grid" x1="' + X0 + '" y1="' + f2(Y(i)) + '" x2="' + X1 + '" y2="' + f2(Y(i)) + '"/>' + word(X0 - 6, f2(Y(i) + 5), i + "°", "end"));
      for (x = 160; x <= 290; x += 2) line.push(f2(X(x)) + "," + f2(Y(fold(x))));
      out.push('<polyline points="' + line.join(" ") + '" style="fill:none;stroke-width:3;stroke:color-mix(in srgb, ' + MARK + ' 78%, var(--ink, #1a1a1a))"/>');
      SEEN.forEach(function (p) { out.push('<circle cx="' + f2(X(p[0])) + '" cy="' + f2(Y(p[1])) + '" r="4" style="stroke:var(--ink, #1a1a1a);stroke-width:1.4;fill:' + (p[2] ? "var(--ink, #1a1a1a)" : "var(--paper, #fff)") + '"/>'); });
      out.push(word(f2(X(201.1) + 7), f2(Y(5.6) - 14), vi ? "CH₃CN, khí" : "CH₃CN, gas"), word(f2(X(247.3) - 2), f2(Y(1.5) - 15), vi ? "HCN, khí" : "HCN, gas"), word(f2(X(163.8) + 14), f2(Y(15.6) - 4), vi ? "tinh thể" : "crystals"));
      for (x = 160; x <= 280; x += 40) out.push(word(f2(X(x)), Y1 + 20, String(x), "middle"));
      out.push(word(X1, Y1 + 39, vi ? "từ B đến N, pm" : "from B to N, pm", "end"), word(X0 - 34, 20, vi ? "góc cụp của fluorine" : "fold of the fluorines"));
      out.push('<circle cx="' + f2(X(v.distance)) + '" cy="' + f2(Y(m.fold)) + '" r="7" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;fill:' + MARK + '"/>');
      return out.join("");
    }
  };
})());
