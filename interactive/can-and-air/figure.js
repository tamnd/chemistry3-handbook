/* S2, chapter 6: four clear plastic cups, cold red, cold blue, warm red, warm blue. The chosen one stands large on the table. Clear drops
   come on a cold cup and join, and in the end one runs down into a wet ring. A warm cup stays dry. */
chbFigure("can-and-air", (function () {
  var FILL = ["#D9433A", "#4A8FD6", "#D9433A", "#4A8FD6"], LINE = ["#8E241C", "#1F4F86", "#8E241C", "#1F4F86"];
  var COUNT = [0, 20, 14, 9], SIZE = [0, 5, 7.5, 10];
  var LAST = [[-42, 124], [-6, 116], [48, 100], [-22, 92], [-48, 66], [-14, 56], [-34, 28], [46, 44]];   // eight drops; the ninth runs down

  function n(v) { return v.toFixed(1); }

  function rect(x, y, w, h, r, fill, line, wide) {
    return '<rect x="' + n(x) + '" y="' + n(y) + '" width="' + n(w) + '" height="' + n(h) + '" rx="' + r + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function oval(x, y, rx, ry, fill, line, wide) {
    return '<ellipse cx="' + n(x) + '" cy="' + n(y) + '" rx="' + n(rx) + '" ry="' + n(ry) + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function path(d, fill, line, wide) {
    return '<path d="' + d + '" fill="' + fill + '" stroke="' + line + '" stroke-width="' + wide + '"/>';
  }

  function wall(k) { return k < 2 ? "#E4F0F7" : "#FDE9C9"; }

  function cup(x, y, w, k) {                                 // y is the line on which it stands, 2 w is its width at the top
    var b = 0.8 * w, h = 2.6 * w, l = 2.0 * w, q = b + (w - b) * l / h, e = 0.2, s;
    s = path("M" + n(x - w) + " " + n(y - h) + "L" + n(x - b) + " " + n(y) + "A" + n(b) + " " + n(e * b) + " 0 0 0 " + n(x + b) + " " + n(y) + "L" + n(x + w) + " " + n(y - h) + "Z", "#FFF8DF", "none", 0);
    s += path("M" + n(x - q + 2) + " " + n(y - l) + "L" + n(x - b + 2) + " " + n(y - 1) + "A" + n(b) + " " + n(e * b) + " 0 0 0 " + n(x + b - 2) + " " + n(y - 1) + "L" + n(x + q - 2) + " " + n(y - l) + "Z", FILL[k], "none", 0);
    s += oval(x, y - l, q - 2, e * q, FILL[k], LINE[k], 1.5);
    s += path("M" + n(x - w) + " " + n(y - h) + "L" + n(x - b) + " " + n(y) + "A" + n(b) + " " + n(e * b) + " 0 0 0 " + n(x + b) + " " + n(y) + "L" + n(x + w) + " " + n(y - h), "none", "#8A6A1E", 2.5);
    return s + oval(x, y - h, w, e * w, "none", "#8A6A1E", 2.5);
  }

  function flake(x, y, r) {                                  // the sign for cold, as on the refrigerator
    var s = "", k;
    for (k = 0; k < 3; k += 1) {
      var u = r * Math.sin(Math.PI * k / 3), v = r * Math.cos(Math.PI * k / 3);
      s += path("M" + n(x - u) + " " + n(y - v) + "L" + n(x + u) + " " + n(y + v), "none", "#3F7FB5", 3);
    }
    return s;
  }

  function drops(x, y, w, step) {                            // the drops, spread over the drink
    var s = "", k, r = SIZE[step], m = COUNT[step], at = [], a, b, half;
    for (k = 0; k < m; k += 1) {
      b = (k + 0.5) / m;                                     // the height goes up evenly, the side jumps by the golden ratio
      a = 2 * ((k * 0.618 + 0.21) % 1) - 1;
      half = w * (0.8 + 0.2 * b * 0.72) - r - 3;
      at.push([a * half, 12 + b * (1.95 * w - 30)]);
    }
    if (step === 3) at = LAST;
    at.forEach(function (p) { s += oval(x + p[0], y - p[1], r, 1.12 * r, "#DDF2FC", "#4C93B5", 1.5) + oval(x + p[0] - 0.3 * r, y - p[1] - 0.35 * r, 0.25 * r, 0.25 * r, "#FFFFFF", "none", 0); });
    return s;
  }

  return {
    view: "0 0 540 300",
    model: function (v) {
      var k = Math.round(v.cup) - 1, step = Math.round(v.minutes / 5), cold = k < 2 ? 1 : 0;
      return { drops: cold ? COUNT[step] : 0, cold: cold, say: cold ? ["coldstart", "small", "large", "ring"][step] : step ? "dry" : "warmstart" };
    },
    draw: function (v) {
      var k = Math.round(v.cup) - 1, step = Math.round(v.minutes / 5), cold = k < 2, s = "", i, x = 370, y = 262, w = 72;
      for (i = 0; i < 4; i += 1) {                           // the four cups to choose from
        var u = 8 + 100 * (i % 2), t = 8 + 146 * Math.floor(i / 2);
        s += rect(u, t, 92, 138, 9, wall(i), i === k ? "#23262E" : "#C9B99C", i === k ? 4 : 1.5) + cup(u + 46, t + 122, 29, i);
        if (i < 2) s += flake(u + 16, t + 17, 9);
      }
      s += rect(214, 8, 318, 284, 10, wall(k), "none", 0) + path("M214 214H532V282A10 10 0 0 1 522 292H224A10 10 0 0 1 214 282Z", "#E8BE8B", "none", 0) + path("M214 214H532", "none", "#A46C3A", 2) + rect(214, 8, 318, 284, 10, "none", "#C9B99C", 2);
      if (cold) s += flake(246, 40, 17);
      if (cold && step === 3) s += oval(x, y + 4, 98, 22, "#A9DBF2", "#4C93B5", 2);
      s += cup(x, y, w, k);
      if (cold && step) s += drops(x, y, w, step);
      if (cold && step === 3) s += path("M" + n(x + 22) + " " + n(y - 118) + "V" + n(y - 14), "none", "#DDF2FC", 7) + oval(x + 22, y - 8, 11, 12.5, "#DDF2FC", "#4C93B5", 1.5);
      return '<g stroke-linejoin="round" stroke-linecap="round">' + s + "</g>";
    },
  };
})());
