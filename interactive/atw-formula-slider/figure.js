/* F6, chapter 6: one analysis and three formulas of water. See figure.yaml. */
chbFigure("atw-formula-slider", (function () {
  var W = 460, H = 236, BLUE = "#1D4ED8", GREY = "#6B7280", RED = "#DC2626";
  var FORMULA = [["H", "O"], ["H", "O", "H"], ["O", "H", "O"]], SAY = ["ho", "hho", "hoo"], NAME = ["HO", "H₂O", "HO₂"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var atoms = FORMULA[v.formula], o = atoms.filter(function (a) { return a === "O"; }).length;
      return { weight: v.ratio * (atoms.length - o) / o, share: 100 * v.ratio / (1 + v.ratio), say: SAY[v.formula] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      var atoms = FORMULA[v.formula], R = 27, BAR = 38, X0 = 98;
      words(12, 20, vi ? "ta giả định" : "we assume", 'font-weight="bold"');
      words(12, 38, (vi ? "nước là " : "water is ") + NAME[v.formula]);
      atoms.forEach(function (a, k) {
        var x = 262 + (k - (atoms.length - 1) / 2) * 2 * R, hex = a === "O" ? RED : GREY;
        out.push('<circle cx="' + x + '" cy="50" r="' + R + '" fill="' + hex + '" fill-opacity="0.18" stroke-width="1.8" ' + ink("stroke", hex) + "/>");
        words(x, 46, a, 'text-anchor="middle" font-weight="bold"');
        words(x, 62, a === "O" ? t.num(m.weight, 2) : t.num(1, 0), 'text-anchor="middle"');
      });
      line(12, 100, W - 12, 100, 'stroke="' + GREY + '" stroke-width="0.8" stroke-dasharray="5 4"');
      words(12, 122, vi ? "cân cho biết" : "the balance says", 'font-weight="bold" ' + ink("fill", BLUE));
      [["hydrogen", 1, GREY], ["oxygen", v.ratio, RED]].forEach(function (b, k) {
        var y = 138 + 32 * k;
        words(X0 - 8, y + 15, b[0], 'text-anchor="end"');
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + t.f2(BAR * b[1]) + '" height="21" fill="' + b[2] + '" fill-opacity="0.35" stroke-width="1" ' + ink("stroke", b[2]) + "/>");
        words(X0 + BAR * b[1] + 7, y + 15, t.num(b[1], k), k ? "" : 'font-weight="bold"');
      });
      words(X0, 222, vi ? "các thanh không biết công thức" : "the bars do not know the formula", ink("fill", GREY));
      return out.join("");
    },
  };
})());
