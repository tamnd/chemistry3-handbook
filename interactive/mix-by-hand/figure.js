/* Q1, chapter 11: covalent terms with a weight of the ionic terms, and the energy at three distances; see figure.yaml. */
chbFigure("mix-by-hand", (function () {
  var W = 400, H = 240, FIRST = "#A21CAF", SECOND = "#15803D", MIXED = "#0E7490", HILL = "#1D4ED8", EV = 27.211386;
  // distance; energy areas of the covalent terms, between both kinds, and of the ionic terms; overlaps (one size for each distance)
  var AT = [["near", 1.4, -5.39034182, -5.1329898846, -5.01001410036, 2.91021634808, 2.69846822933],
            ["middle", 2.5, -3.49020975501, -2.66874223423, -2.93078703767, 2.37432370723, 1.73048827151],
            ["far", 6, -2.33955471502, -0.228409092954, -1.42339457535, 2.0044567291, 0.188822225394]];

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function energy(a, w) { return EV * ((a[2] + 2 * w * a[3] + w * w * a[4]) / (a[5] * (1 + w * w) + 2 * w * a[6]) + 1 / a[1] + 1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = 1 - v.x, m = { ionic: w };
      AT.forEach(function (a) { m[a[0]] = energy(a, w); });
      m.say = v.x < 0.01 ? "first" : v.x > 0.99 ? "second" : Math.abs(v.x - 0.74) < 0.031 ? "best" : v.x < 0.74 ? "before" : "after";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", s = 130, x0 = 26, y0 = 48;
      out.push('<rect class="ref" fill="none" x="' + x0 + '" y="' + y0 + '" width="' + s + '" height="' + s + '"/>');
      out.push('<line class="ref" x1="' + (x0 + s / 2) + '" y1="' + y0 + '" x2="' + (x0 + s / 2) + '" y2="' + (y0 + s) + '"/><line class="ref" x1="' + x0 + '" y1="' + (y0 + s / 2) + '" x2="' + (x0 + s) + '" y2="' + (y0 + s / 2) + '"/>');
      [[0, 0, m.ionic], [1, 1, m.ionic], [0, 1, 1], [1, 0, 1]].forEach(function (f) {
        var x = x0 + s * (0.25 + 0.5 * f[0]), y = y0 + s * (0.75 - 0.5 * f[1]);
        out.push('<circle fill-opacity="0.3" ' + mix("fill", HILL) + ' cx="' + x + '" cy="' + y + '" r="' + t.f2(27 * f[2]) + '"/>');
      });
      [0, 1].forEach(function (i) {
        out.push(text(x0 + s * (0.25 + 0.5 * i), y0 + s + 15, "AB".charAt(i)) + text(x0 - 9, y0 + s * (0.75 - 0.5 * i) + 4, "AB".charAt(i)));
      });
      out.push(text(x0 + s / 2, 24, vi ? "trọng số ở bốn góc" : "weights on the corners"));
      function px(x) { return 204 + 130 * x; }
      function py(e) { return 118 - 14.5 * e; }
      out.push(text(px(0.5), 24, vi ? "năng lượng (eV)" : "energy (eV)"));
      [-4, 0, 4].forEach(function (e) { out.push(text(px(0) - 5, py(e) + 4, String(e).replace("-", "\u2212"), "end")); });
      out.push('<line class="ref" stroke-dasharray="4 3" x1="' + px(0) + '" y1="' + py(0) + '" x2="' + px(1) + '" y2="' + py(0) + '"/>');
      out.push('<line class="ref" x1="' + px(0) + '" y1="32" x2="' + px(0) + '" y2="194"/><line class="ref" x1="' + px(0) + '" y1="194" x2="' + px(1) + '" y2="194"/>');
      AT.forEach(function (a) {
        var l = [], x;
        for (x = 0; x <= 1.0001; x += 0.02) { l.push(t.f2(px(x)) + "," + t.f2(py(energy(a, 1 - x)))); }
        out.push('<polyline fill="none" stroke="currentColor" stroke-width="1.6" points="' + l.join(" ") + '"/>');
        out.push('<circle r="4.5" ' + mix("fill", MIXED) + ' cx="' + t.f2(px(v.x)) + '" cy="' + t.f2(py(m[a[0]])) + '"/>');
        out.push(text(px(1) + 8, t.f2(py(energy(a, 0)) + 4), t.num(a[1], a[1] === 6 ? 0 : 1) + " bohr", "start"));
      });
      out.push("<g " + mix("fill", FIRST) + ">" + text(px(0), 212, vi ? "thứ nhất" : "first") + "</g><g " + mix("fill", SECOND) + ">" + text(px(1), 212, vi ? "thứ hai" : "second") + "</g>");
      return out.join("");
    },
  };
})());
