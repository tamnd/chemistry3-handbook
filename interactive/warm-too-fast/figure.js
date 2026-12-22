/* F2, chapter 10: a block that climbs, and a powder that follows it 20 seconds later. */
chbFigure("warm-too-fast", (function () {
  var W = 400, H = 240, MELTS = 395.52 - 273.15, LATE = 1 / 3, START = 115, HIGH = 131, LEFT = 46, RIGHT = 386, TOP = 18, FOOT = 200;

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var error = v.speed * LATE;
      return { reads: MELTS + error, error: error, wait: (MELTS - START) / v.speed + LATE, say: v.speed <= 1.5 ? "slow" : v.speed <= 5 ? "middle" : "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", span = 1.25 * m.wait, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function px(u) { return t.f2(LEFT + (RIGHT - LEFT) * u / span); }
      function py(c) { return t.f2(FOOT - (FOOT - TOP) * (c - START) / (HIGH - START)); }
      function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a + '" y1="' + b + '" x2="' + c + '" y2="' + d + '"/>'; }
      [115, 120, 125, 130].forEach(function (c) {
        out.push(line("grid", LEFT, py(c), RIGHT, py(c)), '<text class="num" x="' + (LEFT - 6) + '" y="' + (+py(c) + 4) + '" text-anchor="end">' + c + "</text>");
      });
      out.push('<text class="lab" x="' + LEFT + '" y="12" text-anchor="start">°C</text>', line("axis", LEFT, FOOT, RIGHT, FOOT));
      out.push(line("ref", LEFT, py(MELTS), RIGHT, py(MELTS)));
      out.push(line("alt", px(0), py(START), px(m.wait), py(m.reads)), line("path", px(LATE), py(START), px(m.wait), py(MELTS)));
      out.push(line("line", px(m.wait), py(MELTS), px(m.wait), py(m.reads)));
      out.push('<circle class="dot" r="5" cx="' + px(m.wait) + '" cy="' + py(m.reads) + '"/>', '<circle class="dot-a" r="5" cx="' + px(m.wait) + '" cy="' + py(MELTS) + '"/>');
      out.push('<text class="lab" x="' + (+px(m.wait) - 10) + '" y="' + (+py(m.reads) - 6) + '" text-anchor="end">' + (vi ? "khối kim loại" : "block") + "</text>");
      out.push('<text class="lab" x="' + (+px(m.wait) + 10) + '" y="' + (+py(MELTS) + 16) + '" text-anchor="start">' + (vi ? "bột" : "powder") + "</text>");
      out.push('<text class="num" x="' + RIGHT + '" y="' + (FOOT + 18) + '" text-anchor="end">' + t.num(span, 1) + (vi ? " phút" : " min") + "</text>", '<text class="num" x="' + LEFT + '" y="' + (FOOT + 18) + '">0</text>');
      return out.join("");
    },
  };
})());
