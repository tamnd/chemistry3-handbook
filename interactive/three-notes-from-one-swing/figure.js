/* P5, chapter 7: a fast wave with a height that breathes, and the three steady waves in it. See figure.yaml. */
chbFigure("three-notes-from-one-swing", (function () {
  var W = 460, H = 400, SHAKE = "#C2410C", TAU = 2 * Math.PI, N = 900;
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(s) { return 110 + 170 * s; }
  function curve(f, y, colour, f2, more) {
    var d = "", i;
    for (i = 0; i <= N; i++) d += (i ? "L" : "M") + f2(X(2 * i / N)) + " " + f2(y - 30 * f(2 * i / N));
    return '<path d="' + d + '" style="fill:none;stroke:' + colour + ';stroke-width:1.2;' + (more || "") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { slow: v.fast - 1, quick: v.fast + 1, side: v.part / 2, say: v.part < 1 ? "one" : "three" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.part / 100, black = "var(--ink, #1a1a1a)", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function name(y, s, colour) { return text("lab", 102, y + 5, s, "end").replace("<text ", '<text style="fill:' + colour + '" '); }
      function note(k, high) { return function (s) { return high * Math.cos(TAU * (v.fast + k) * s); }; }
      out += curve(function (s) { return (1 + p * Math.cos(TAU * s)) * Math.cos(TAU * v.fast * s); }, 62, black, t.f2);
      if (v.part > 0) out += curve(function (s) { return 1 + p * Math.cos(TAU * s); }, 62, ink(SHAKE), t.f2, "stroke-dasharray:4 3");
      out += name(62, vi ? "lưỡng cực" : "the dipole", black) + text("lab", 60, 122, "=");
      out += curve(note(0, 1), 158, black, t.f2) + name(158, vi ? "nhịp của đèn" : "beat of lamp", black);
      out += curve(note(-1, p / 2), 214, ink(SHAKE), t.f2) + name(214, vi ? "chậm hơn" : "slower", ink(SHAKE));
      out += curve(note(1, p / 2), 256, ink(SHAKE), t.f2) + name(256, vi ? "nhanh hơn" : "faster", ink(SHAKE));
      out += text("num", 450, 286, vi ? "thời gian: hai lượt múa" : "time: two dances", "end");
      function B(f) { return 110 + 340 * (13.5 - f) / 11; }
      out += '<path class="axis" d="M110 360H450" style="fill:none"/>';
      [4, 6, 8, 10, 12].forEach(function (f) { out += '<path class="axis" d="M' + t.f2(B(f)) + ' 360v4"/>' + text("num", B(f), 376, f); });
      out += '<path d="M' + t.f2(B(v.fast)) + ' 360V306" style="stroke:' + black + ';stroke-width:3.4"/>';
      if (v.part > 0) [-1, 1].forEach(function (k) { out += '<path d="M' + t.f2(B(v.fast + k)) + " 360V" + t.f2(360 - 0.54 * m.side) + '" style="stroke:' + ink(SHAKE) + ';stroke-width:2.6"/>'; });
      out += name(340, vi ? "các nốt" : "the notes", black);
      return out + text("num", 280, 393, vi ? "số lượt đung đưa trong một điệu múa, nhiều năng lượng ở bên trái" : "swings in one dance, more energy on the left");
    }
  };
})());
