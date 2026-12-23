/* Q1, chapter 11: the chances of the four corners for both pictures of H2, against the distance; see figure.yaml. */
chbFigure("where-are-they-when-far", (function () {
  var W = 400, H = 250, FIRST = "#A21CAF", SECOND = "#15803D";

  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 80%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function same(R) {                                     // both electrons in one half, for one electron at each atom
    var q = Math.exp(-R) * (1 + R / 2) / 2, S = Math.exp(-R) * (1 + R + R * R / 3);
    return (2 * q * (1 - q) + S * S / 2) / (1 + S * S);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = 100 * same(v.d);
      return { first: 50, second: s, say: s > 38 ? "near" : s > 10 ? "between" : "far" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", s = 130, y0 = 38;
      function sheet(x0, col, both) {
        out.push('<rect class="ref" fill="none" x="' + x0 + '" y="' + y0 + '" width="' + s + '" height="' + s + '"/>');
        out.push('<line class="ref" x1="' + (x0 + s / 2) + '" y1="' + y0 + '" x2="' + (x0 + s / 2) + '" y2="' + (y0 + s) + '"/><line class="ref" x1="' + x0 + '" y1="' + (y0 + s / 2) + '" x2="' + (x0 + s) + '" y2="' + (y0 + s / 2) + '"/>');
        [[0, 0, both / 2], [1, 1, both / 2], [0, 1, 50 - both / 2], [1, 0, 50 - both / 2]].forEach(function (f) {
          var x = x0 + s * (0.25 + 0.5 * f[0]), y = y0 + s * (0.75 - 0.5 * f[1]);
          out.push('<circle fill-opacity="0.3" ' + mix("fill", col) + ' cx="' + x + '" cy="' + y + '" r="' + t.f2(30 * Math.sqrt(f[2] / 50)) + '"/>' + text(x, y + 4, t.num(f[2], 0) + " %"));
        });
        [0, 1].forEach(function (i) {
          out.push(text(x0 + s * (0.25 + 0.5 * i), y0 + s + 15, "AB".charAt(i)) + text(x0 - 9, y0 + s * (0.75 - 0.5 * i) + 4, "AB".charAt(i)));
        });
      }
      sheet(44, FIRST, 50);
      sheet(238, SECOND, m.second);
      out.push(text(109, 24, vi ? "cả hai trong một orbital" : "both in one orbital") + text(303, 24, vi ? "mỗi nguyên tử một electron" : "one at each atom"));
      var x1 = t.f2(200 - 17 * v.d), x2 = t.f2(200 + 17 * v.d), y = 212;
      out.push('<line class="ref" x1="' + x1 + '" y1="' + y + '" x2="' + x2 + '" y2="' + y + '"/>');
      [[x1, "A"], [x2, "B"]].forEach(function (p) { out.push('<circle fill="currentColor" r="5" cx="' + p[0] + '" cy="' + y + '"/>' + text(p[0], y + 21, p[1])); });
      return out.join("");
    },
  };
})());
