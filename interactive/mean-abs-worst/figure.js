/* Q2, chapter 12: ten errors, one after the other, with the mean error, the mean absolute error and the worst case. See figure.yaml.
   The still twin is figs/Q2/q2-12-mean-abs-worst.py. */
chbFigure("mean-abs-worst", (function () {
  var W = 440, H = 300, X0 = 44, X1 = 338, Y0 = 178, UNIT = 18.5;
  var D = [2.6359, 1.5481, 4.3932, 0.3766, 0.4602, 6.7362, 6.7362, 1.2134, -2.9288, -3.389];
  var NAMES = { en: ["ethane", "hexane", "ethylene", "benzene", "toluene", "methanol", "ethanol", "acetone", "methyl acetate", "ethyl acetate"],
    vi: ["etan", "hexan", "etilen", "benzen", "toluen", "metanol", "etanol", "axeton", "metyl axetat", "etyl axetat"] };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, paint, more) {
    return "<line " + paint + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (more || "") + "/>";
  }
  function sum(a) { return a.reduce(function (s, x) { return s + x; }, 0); }
  function Y(v) { return Y0 - UNIT * v; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = D.slice(0, v.n), b = a.map(Math.abs), w = Math.max.apply(null, b), mean = sum(a) / v.n;
      var say = v.n === 1 ? "one" : b[v.n - 1] === w ? "record" : "down";
      return { mean: mean, size: sum(b) / v.n, worst: w, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      for (k = -4; k <= 8; k += 2) {
        out.push(line(X0, Y(k), X1, Y(k), 'stroke="currentColor"', ' stroke-opacity="' + (k ? 0.15 : 0.9) + '"'));
        out.push(text(X0 - 6, Y(k) + 4, t.num(k, 0), "end"));
      }
      D.slice(0, v.n).forEach(function (e, i) {
        var x = X0 + 16 + 29 * i, last = i === v.n - 1;
        out.push(line(x, Y(0), x, Y(e), ink("stroke", "#B45309"), ' stroke-width="1.5"'));
        out.push("<circle " + ink("fill", "#B45309") + ' cx="' + x + '" cy="' + Y(e).toFixed(1) + '" r="' + (last ? 6 : 4) + '"/>');
        if (last) out.push(text(Math.max(70, Math.min(x, X1 - 20)), 278, (vi ? "mới: " : "new: ") + NAMES[vi ? "vi" : "en"][i] + ", " + t.num(e, 1)));
      });
      var rows = [[m.worst, "#BE123C", vi ? "tệ nhất" : "worst"], [m.size, "#1D4ED8", vi ? "tuyệt đối" : "absolute"], [m.mean, "#166534", vi ? "trung bình" : "mean"]], y = -99;
      rows.forEach(function (r) {
        out.push(line(X0, Y(r[0]), X1, Y(r[0]), ink("stroke", r[1]), ' stroke-width="2" stroke-dasharray="6 4"'));
        y = Math.max(Y(r[0]) + 4, y + 15);
        out.push("<g " + ink("fill", r[1]) + ">" + text(X1 + 6, y, r[2] + " " + t.num(r[0], 1), "start") + "</g>");
      });
      out.push(text(6, 14, vi ? "sai số, kJ/mol" : "error, kJ/mol", "start"));
      return out.join("");
    },
  };
})());
