/* F1, chapter 2: the eight currents of 1900 on two papers. The reader sets a half-life and a rest current that does not
   decay. The rest is taken away from each reading, and the line gets the height at which the points lie evenly round it.
   The numbers are those of data/F1/rutherford-1900/extract/run.csv. The still picture is figs/F1/f1-02-emanation-1900.py. */
chbFigure("emanation-1900", (function () {
  var T = [0, 28, 62, 118, 155, 210, 272, 360], C = [1, 0.69, 0.51, 0.23, 0.14, 0.067, 0.041, 0.018];
  var W = 430, H = 214, Y0 = 176, Y1 = 26, WIDE = 164, XA = 34, XB = 256, LOW = -2.7, TOP = Math.log10(1.4);

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, sq = 0, b, d, miss;
      T.forEach(function (t, i) { sum += Math.log(C[i] - v.rest) + Math.LN2 * t / v.half; });
      b = sum / 8;
      T.forEach(function (t, i) { d = Math.log(C[i] - v.rest) + Math.LN2 * t / v.half - b; sq += d * d; });
      miss = 100 * (Math.exp(Math.sqrt(sq / 8)) - 1);
      return { height: Math.exp(b), miss: miss, say: v.rest > 0 ? "rest" : miss < 13 ? "best" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var name = v.rest > 0 ? (vi ? "dòng điện trừ phần dư" : "current less the rest") : (vi ? "dòng điện" : "current");
      function plot(x0, low, top, ticks, at) {
        var X = function (s) { return x0 + WIDE * s / 400; }, Y = function (y) { return Y0 - (Y0 - Y1) * (y - low) / (top - low); };
        ticks.forEach(function (k) {
          out.push('<path class="grid" d="M' + x0 + " " + t.f2(Y(at(k))) + "h" + WIDE + '"/>', text("num", x0 - 5, Y(at(k)) + 3.5, t.num(k, k < 0.1 && k > 0 ? 2 : k < 1 && k > 0 ? 1 : 0), "end"));
        });
        [0, 100, 200, 300, 400].forEach(function (s) {
          out.push('<path class="axis" d="M' + X(s) + " " + Y0 + 'v4"/>', text("num", X(s), Y0 + 16, s));
        });
        out.push('<path class="axis" d="M' + x0 + " " + (Y1 - 6) + "V" + Y0 + "h" + (WIDE + 4) + '"/>');
        out.push(text("lab", x0 + WIDE + 4, Y0 + 32, vi ? "thời gian (s)" : "time (s)", "end"), text("lab", x0 - 4, Y1 - 12, name, "start"));
        var pts = [], s, y;
        for (s = 0; s <= 400; s += 4) {
          y = at(m.height * Math.pow(0.5, s / v.half));
          if (y >= low && y <= top) pts.push(t.f2(X(s)) + "," + t.f2(Y(y)));
        }
        out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
        T.forEach(function (q, i) {
          out.push('<circle class="dot-a" cx="' + t.f2(X(q)) + '" cy="' + t.f2(Y(at(C[i] - v.rest))) + '" r="3.6"/>');
        });
      }
      plot(XA, 0, 1.4, [0, 0.5, 1], function (y) { return y; });
      plot(XB, LOW, TOP, [0.01, 0.1, 1], Math.log10);
      return out.join("");
    },
  };
})());
