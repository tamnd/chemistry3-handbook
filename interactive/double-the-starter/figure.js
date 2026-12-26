/* M1, chapter 7: five bars against the amount of the starter. See figure.yaml. */
chbFigure("double-the-starter", (function () {
  var W = 420, H = 236, ZERO = 196, UNIT = 42, BLUE = "#1D4ED8", RED = "#BE123C", ORANGE = "#B45309", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.sqrt(v.a);
      return { speed: r, length: 1 / r, say: Math.abs(v.a - 1) < 0.001 ? "same" : v.a > 1 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      for (k = 0; k <= 4; k++) {
        out.push('<line x1="30" y1="' + (ZERO - UNIT * k) + '" x2="412" y2="' + (ZERO - UNIT * k) + '" style="stroke-width:' + (k === 1 ? 1.6 : 0.8) + ";stroke-dasharray:" + (k === 1 ? "6 4" : "none") + ";stroke-opacity:" + (k === 1 ? 1 : 0.4) + ";" + ink("stroke", GREY) + '"/>');
        out.push(text(22, ZERO - UNIT * k + 5, String(k), "end"));
      }
      [[vi ? "ra đời" : "births", v.a, GREY], [vi ? "đang lớn" : "living", m.speed, RED], [vi ? "tốc độ" : "speed", m.speed, BLUE], [vi ? "đời" : "life", m.length, RED], [vi ? "độ dài" : "length", m.length, ORANGE]].forEach(function (b, i) {
        var x = 44 + 74 * i, h = UNIT * b[1];
        out.push('<rect x="' + x + '" y="' + t.f2(ZERO - h) + '" width="52" height="' + t.f2(h) + '" style="fill-opacity:.55;stroke-width:1.5;' + ink("fill", b[2]) + ";" + ink("stroke", b[2]) + '"/>');
        out.push(text(x + 26, ZERO - h - 6, t.num(b[1], 2)), text(x + 26, 218, b[0]));
      });
      return out.join("");
    }
  };
})());
