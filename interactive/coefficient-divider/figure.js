/* P4, chapter 1: the slope of one substance divided by its number in the equation; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("coefficient-divider", (function () {

  var W = 460, H = 232, K = 0.0900, P0 = 331.3 * 0.133322;    // 1/min, kPa of N2O5 at the start
  var NAME = ["N\u2082O\u2085", "NO\u2082", "O\u2082"], TURN = [-1, 2, 0.5], COL = ["#1D4ED8", "#B45309", "#86198F"], CARD = "#0F6868";
  var EQ = ["N\u2082O\u2085 \u2192 2 NO\u2082 + \u00BD O\u2082", "2 N\u2082O\u2085 \u2192 4 NO\u2082 + O\u2082"];
  function p(i, t) { return i === 0 ? P0 * Math.exp(-K * t) : TURN[i] * P0 * (1 - Math.exp(-K * t)); }

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = v.what - 1, slope = TURN[i] * K * P0, front = TURN[i] * v.way;
      return { slope: slope, front: front, rate: slope / front, say: v.way === 1 ? "single" : "double" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i = v.what - 1, f, len, a, b, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [36, 26, 206, 190], [0, 5, 10, 15, 20], [0, 20, 40, 60, 80], '<tspan class="it">t</tspan> (min)', '<tspan class="it">p</tspan> (kPa)', t);
      [0, 1, 2].forEach(function (j) { out.push(f.curve(function (x) { return p(j, x); }, 0, 20, COL[j], j === i ? 2.4 : 0.8)); });
      len = [7, 9, 20][i];
      a = p(i, 0); b = a + m.slope * len;
      out.push(line("path", f.X(0), f.Y(a), f.X(len), f.Y(b)));
      [0, 1, 2].forEach(function (j) { out.push(text("lab", 212, f.Y(p(j, 20)) + [2, 4, 0][j], NAME[j], "start", " " + ink("fill", COL[j]))); });
      out.push('<rect x="252" y="40" width="200" height="126" rx="6" fill-opacity="0.08" stroke-width="1" fill="' + CARD + '" ' + ink("stroke", CARD) + "/>");
      out.push(text("lab", 352, 66, EQ[v.way - 1]));
      y = 104;
      out.push(text("lab", 352, y, (vi ? "độ dốc " : "slope ") + t.num(m.slope, 2)), text("lab", 352, y + 20, (vi ? "chia cho " : "divided by ") + t.num(m.front, m.front === 0.5 ? 1 : 0)));
      out.push(text("lab", 352, y + 44, "= " + t.num(m.rate, 2) + " kPa/min", "middle", " " + ink("fill", CARD)));
      return out.join("");
    },
  };
})());
