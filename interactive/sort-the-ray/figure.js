/* P10, chapter 1: a ray and three gates, paper, aluminium and lead; see figure.yaml. The thicknesses are not to scale. */
chbFigure("sort-the-ray", (function () {
  var W = 430, H = 200, Y = 105, START = 44, GATES = [[130, 135], [226, 240], [318, 356]], END = 416;
  var HUE = ["#A16207", "#1D4ED8", "#15803D"], SIGN = ["α", "β", "γ"], FILL = ["#FFFFFF", "#D5DAE1", "#8D949F"];

  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(hue, x0, x1, w) {
    return '<line stroke-width="' + w + '" stroke="' + hue + '" style="stroke:' + mix(hue) + '" x1="' + x0 + '" y1="' + Y + '" x2="' + x1 + '" y2="' + Y + '"/>';
  }
  function wave(hue, x0, x1, w) {
    var d = "", x;
    for (x = x0; x <= x1; x += 1) d += (x === x0 ? "M" : "L") + x + " " + (Y + 4 * Math.sin((x - START) * 0.55)).toFixed(1);
    return '<path fill="none" stroke-width="' + w + '" stroke="' + hue + '" style="stroke:' + mix(hue) + '" d="' + d + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var stop = v.ray, passed = v.ray === 3 ? v.gate : Math.min(v.gate, v.ray - 1);
      var say = v.gate === 0 ? "guess" : v.ray === 3 ? (v.gate === 3 ? "weaker" : "through") : v.gate < stop ? "through" : v.ray === 1 ? "paper" : "metal";
      return { passed: passed, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", hue = HUE[v.ray - 1], names = vi ? ["giấy", "nhôm", "chì"] : ["paper", "aluminium", "lead"];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, mid, stopped = v.ray < 3 && v.gate >= v.ray, x1;
      for (k = 0; k < 3; k += 1) {
        mid = (GATES[k][0] + GATES[k][1]) / 2;
        out.push('<rect x="' + GATES[k][0] + '" y="42" width="' + (GATES[k][1] - GATES[k][0]) + '" height="126" fill="' + FILL[k] + '" stroke="#4B5563" stroke-width="' + (v.gate === k + 1 ? 2.4 : 1) + '"/>');
        out.push(text("lab", mid, 30, names[k]));
      }
      if (stopped) {
        x1 = (GATES[v.ray - 1][0] + GATES[v.ray - 1][1]) / 2;
      } else {
        x1 = v.gate === 0 ? 96 : v.gate === 3 ? GATES[2][0] : GATES[v.gate - 1][1] + 40;
      }
      out.push(v.ray === 3 ? wave(hue, START, x1, 2.6) : line(hue, START, x1, v.ray === 1 ? 4 : 2.6));
      if (v.ray === 3 && v.gate === 3) out.push(wave(hue, GATES[2][0], GATES[2][1], 1.8), wave(hue, GATES[2][1], END, 1));
      if (stopped) {
        out.push('<path fill="none" stroke-width="3" stroke="' + hue + '" style="stroke:' + mix(hue) + '" d="M' + (x1 - 7) + " " + (Y - 7) + "L" + (x1 + 7) + " " + (Y + 7) + "M" + (x1 - 7) + " " + (Y + 7) + "L" + (x1 + 7) + " " + (Y - 7) + '"/>');
        out.push(text("lab", x1, 188, vi ? "dừng ở đây" : "ends here"));
      } else if (v.ray === 3 && v.gate === 3) {
        out.push(text("lab", 388, 188, vi ? "còn một phần" : "a part is left"));
      } else {
        out.push('<circle r="5" fill="' + hue + '" style="fill:' + mix(hue) + '" cx="' + x1 + '" cy="' + Y + '"/>');
      }
      out.push(text("lab", 22, Y + 5, SIGN[v.ray - 1]));
      return out.join("");
    },
  };
})());
