/* B2, chapter 14: nine stations, thirteen streets, and the ones that are open in each of four hours; see figure.yaml. */
chbFigure("four-hours-one-map", (function () {
  var W = 460, H = 270, INK = "#1F2937", PALE = "#C5CAD1", RED = "#BE123C";
  // the middle, half of the width, and the name in two languages
  var PLACE = { glycogen: [70, 58, "glycogen", "glycogen"], glucose: [225, 58, "glucose", "glucose"], fat: [378, 58, "fat", "chất béo"],
    lactate: [70, 146, "lactate", "lactate"], pyruvate: [225, 146, "pyruvate", "pyruvate"], fatty: [378, 146, "fatty acids", "acid béo"],
    fire: [70, 234, "fire, ATP", "lửa, ATP"], acetyl: [225, 234, "acetyl", "acetyl"], ketone: [378, 234, "ketone bodies", "thể ketone"] };
  var WIDE = { glycogen: 34, glucose: 32, fat: 32, lactate: 32, pyruvate: 34, fatty: 38, fire: 36, acetyl: 30, ketone: 48 };
  var ROADS = [["glucose", "glycogen"], ["glycogen", "glucose"], ["glucose", "pyruvate"], ["pyruvate", "glucose"], ["pyruvate", "lactate"], ["lactate", "pyruvate"], ["pyruvate", "acetyl"],
    ["acetyl", "fire"], ["fat", "fatty"], ["fatty", "fat"], ["fatty", "acetyl"], ["acetyl", "ketone"], ["ketone", "acetyl"]];
  // the width of each street in the order of ROADS: 0 closed, 1 thin, 2 middle, 3 wide
  var HOURS = [[3, 0, 3, 0, 0, 0, 3, 3, 0, 3, 0, 0, 0], [0, 3, 3, 0, 3, 0, 3, 3, 3, 0, 3, 0, 0], [0, 3, 1, 3, 0, 2, 1, 3, 3, 0, 3, 2, 0], [0, 3, 1, 3, 0, 2, 1, 3, 3, 0, 3, 3, 0]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function arrow(f2, p, q, size) {
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.hypot(dx, dy), w = size ? 0.6 + 1.3 * size : 1, h = size ? 5 + 1.6 * size : 5, c = size ? INK : PALE, u, v, e;
    dx /= n; dy /= n; u = -dy * h * 0.55; v = dx * h * 0.55; e = [q[0] - dx * h, q[1] - dy * h];
    return '<path fill="none" stroke-width="' + f2(w) + '" ' + ink("stroke", c) + ' d="M' + f2(p[0]) + " " + f2(p[1]) + "L" + f2(e[0]) + " " + f2(e[1]) + '"/><path ' + ink("fill", c) + ' d="M' +
      f2(q[0]) + " " + f2(q[1]) + "L" + f2(e[0] + u) + " " + f2(e[1] + v) + "L" + f2(e[0] - u) + " " + f2(e[1] - v) + 'Z"/>';
  }
  function open(v) { return HOURS[Math.round(v.hour) - 1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { open: open(v).filter(function (w) { return w > 0; }).length, say: ["meal", "run", "morning", "missing"][Math.round(v.hour) - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.hour), now = open(v), alive = {}, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      ROADS.forEach(function (r, i) {
        var a = PLACE[r[0]], b = PLACE[r[1]], two = ROADS.some(function (s) { return s[0] === r[1] && s[1] === r[0]; }) ? 6 : 0, d, p, q;
        if (now[i]) { alive[r[0]] = true; alive[r[1]] = true; }
        if (a[1] === b[1]) { d = b[0] > a[0] ? 1 : -1; p = [a[0] + d * (WIDE[r[0]] + 4), a[1] - d * two]; q = [b[0] - d * (WIDE[r[1]] + 4), b[1] - d * two]; }
        else if (a[0] === b[0]) { d = b[1] > a[1] ? 1 : -1; p = [a[0] + d * two, a[1] + d * 18]; q = [b[0] + d * two, b[1] - d * 18]; }
        else { p = [a[0] - 24, a[1] + 18]; q = [b[0] + 20, b[1] - 18]; }
        out += arrow(t.f2, p, q, now[i]);
      });
      Object.keys(PLACE).forEach(function (k) {
        var s = PLACE[k], up = n === 4 && (k === "glucose" || k === "fatty" || k === "ketone");
        out += '<rect class="bg" x="' + (s[0] - WIDE[k]) + '" y="' + (s[1] - 14) + '" width="' + 2 * WIDE[k] + '" height="28" rx="6"/><rect fill="' + (up ? RED : "none") + '" fill-opacity="0.14" stroke-width="' + (up ? 2.6 : 1.2) + '" ' +
          ink("stroke", up ? RED : alive[k] ? INK : PALE) + ' x="' + (s[0] - WIDE[k]) + '" y="' + (s[1] - 14) + '" width="' + 2 * WIDE[k] + '" height="28" rx="6"/>';
        out += "<g" + (alive[k] ? "" : ' opacity="0.45"') + ">" + text("num", s[0], s[1] + 4, s[vi ? 3 : 2]) + "</g>";
      });
      return out + text("lab", W / 2, 22, (vi ? ["sau bữa ăn", "lúc chạy", "buổi sáng", "không có insulin"] : ["after a meal", "on a run", "in the morning", "without insulin"])[n - 1]);
    },
  };
})());
