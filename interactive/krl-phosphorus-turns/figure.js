/* F6, chapter 7: four atoms of phosphorus that you can turn. See figure.yaml. */
chbFigure("krl-phosphorus-turns", (function () {
  var W = 460, H = 262, GREY = "#6B7280", ORANGE = "#C2570C", GREEN = "#0F6B5F", CX = 138, CY = 131, UNIT = 0.66, R = 27;
  var E = 221 / Math.sqrt(8), CORNER = [[E, E, E], [E, -E, -E], [-E, E, -E], [-E, -E, E]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  function turned(p, turn, tilt) {
    var a = turn * Math.PI / 180, b = tilt * Math.PI / 180;
    var x = p[0] * Math.cos(a) + p[2] * Math.sin(a), z = p[2] * Math.cos(a) - p[0] * Math.sin(a);
    return [x, p[1] * Math.cos(b) - z * Math.sin(b), p[1] * Math.sin(b) + z * Math.cos(b)];
  }
  function atoms(v) { return CORNER.map(function (p) { return turned(p, v.turn, v.tilt); }); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var P = atoms(v), d = [], i, j;
      for (i = 0; i < 4; i++) for (j = 0; j < i; j++) d.push(Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]));
      d.sort(function (a, b) { return a - b; });
      return { near: d[0], far: d[5], say: d[0] < 20 ? "hidden" : d[0] > 150 ? "square" : d[2] < 137 && d[3] > 205 ? "triangle" : "any" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      var P = atoms(v), parts = [], i, j;
      for (i = 0; i < 4; i++) {
        parts.push([P[i][2], "ball", i]);
        for (j = 0; j < i; j++) parts.push([(P[i][2] + P[j][2]) / 2, "stick", i, j]);
      }
      parts.sort(function (a, b) { return a[0] - b[0]; });
      function X(p) { return CX + UNIT * p[0]; }
      function Y(p) { return CY - UNIT * p[1]; }
      parts.forEach(function (s) {
        var a = P[s[2]], near = (s[0] + 136) / 272;
        if (s[1] === "stick") {
          var b = P[s[3]], g = 0.17, x1 = X(a) + g * (X(b) - X(a)), y1 = Y(a) + g * (Y(b) - Y(a)), x2 = X(b) - g * (X(b) - X(a)), y2 = Y(b) - g * (Y(b) - Y(a));
          line(x1, y1, x2, y2, 'stroke="#6B7280" stroke-width="9"');
          line(x1, y1, x2, y2, 'stroke="#D5D9E0" stroke-width="6.5"');
          return;
        }
        out.push('<circle cx="' + t.f2(X(a)) + '" cy="' + t.f2(Y(a)) + '" r="' + t.f2(R - 4 + 4 * near) + '" fill="#F3C39E" stroke="' + ORANGE + '" stroke-width="' + t.f2(1 + 1.2 * near) + '"/>');
        out.push('<text x="' + t.f2(X(a)) + '" y="' + t.f2(Y(a) + 4.5) + '" text-anchor="middle" fill="#3A1D06" font-weight="bold">P</text>');
      });
      words(286, 60, vi ? "trong phân tử" : "in the molecule", 'font-weight="bold" ' + ink("fill", GREEN));
      words(286, 80, vi ? "mọi cặp: 221 pm" : "each pair: 221 pm");
      words(286, 98, vi ? "sáu cặp" : "six pairs");
      words(286, 140, vi ? "trên hình" : "on the picture", 'font-weight="bold" ' + ink("fill", ORANGE));
      words(286, 160, (vi ? "ngắn nhất: " : "shortest: ") + t.num(m.near, 0) + " pm");
      words(286, 178, (vi ? "dài nhất: " : "longest: ") + t.num(m.far, 0) + " pm");
      return out.join("");
    },
  };
})());
