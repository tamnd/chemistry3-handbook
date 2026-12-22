/* F2, chapter 10: two powders ground together, and the temperature at which the mix is clear. */
chbFigure("mix-and-melt", (function () {
  var W = 400, H = 250, R = 8.314462618, ZERO = 273.15, LEFT = 46, RIGHT = 384, TOP = 20, FOOT = 200, LOW = 75, HIGH = 145;
  var UREA = [406.0, 14600], CINNAMIC = [406.1, 22600], BENZOIC = [395.52, 18000];
  var PAIRS = [[UREA, UREA], [UREA, CINNAMIC], [BENZOIC, CINNAMIC]];
  var NAMES = { en: [["urea", "urea"], ["urea", "cinnamic acid"], ["benzoic acid", "cinnamic acid"]], vi: [["urea", "urea"], ["urea", "cinnamic acid"], ["benzoic acid", "cinnamic acid"]] };

  function ends(solid, x) {
    return x >= 1 ? -ZERO : 1 / (1 / solid[0] - R * Math.log(1 - x) / solid[1]) - ZERO;
  }
  function clear(pair, x) {
    return pair[0] === pair[1] ? pair[0][0] - ZERO : Math.max(ends(pair[0], x), ends(pair[1], 1 - x));
  }
  function px(x) { return LEFT + (RIGHT - LEFT) * x; }
  function py(t) { return FOOT - (FOOT - TOP) * (t - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pair = PAIRS[Math.round(v.pair) - 1], x = v.share / 100, t = clear(pair, x), pure = Math.min(pair[0][0], pair[1][0]) - ZERO, fall = pure - t;
      return { t: t, fall: Math.max(0, fall), say: pair[0] === pair[1] ? "same" : x === 0 || x === 1 ? "pure" : fall > 5 ? "far" : fall <= 0 ? "between" : "near" };
    },
    draw: function (v, m, t) {
      var k = Math.round(v.pair) - 1, pair = PAIRS[k], names = (NAMES[t.lang] || NAMES.en)[k], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, d = [], y;
      for (i = 80; i <= 140; i += 20) {
        y = t.f2(py(i));
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + y + '" x2="' + RIGHT + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      out.push('<text class="lab" x="' + LEFT + '" y="13" text-anchor="start">°C</text>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      for (i = 0; i <= 100; i += 1) d.push((i ? "L" : "M") + t.f2(px(i / 100)) + " " + t.f2(py(clear(pair, i / 100))));
      out.push('<path class="path" d="' + d.join("") + '"/>');
      out.push('<line class="ref" x1="' + t.f2(px(v.share / 100)) + '" y1="' + FOOT + '" x2="' + t.f2(px(v.share / 100)) + '" y2="' + t.f2(py(m.t)) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(v.share / 100)) + '" cy="' + t.f2(py(m.t)) + '"/>');
      out.push('<text class="lab" x="' + LEFT + '" y="' + (FOOT + 18) + '" text-anchor="start">' + names[0] + "</text>");
      out.push('<text class="lab" x="' + RIGHT + '" y="' + (FOOT + 18) + '" text-anchor="end">' + names[1] + "</text>");
      return out.join("");
    },
  };
})());
