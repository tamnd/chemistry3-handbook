/* P4, chapter 1: a reaction that gets faster and a sensor with 5 s; see figure.yaml. The colours are those of the volume
   (figs/P4/_p4.py). */
chbFigure("sensor-lag-slider", (function () {

  var W = 460, H = 232, TAU = 5;                                                 // s
  function truth(k, t) { return Math.exp(-k * t); }
  function reading(k, t) {
    var q = k * TAU;
    if (Math.abs(q - 1) < 1e-6) return (1 + t / TAU) * Math.exp(-t / TAU);
    return (Math.exp(-k * t) - q * Math.exp(-t / TAU)) / (1 - q);
  }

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
      var tail = Math.min(v.k, 1 / TAU);
      return { k: v.k, tail: tail, times: v.k / tail, say: Math.abs(v.k - 1 / TAU) < 1e-6 ? "equal" : v.k < 0.05 ? "slow" : v.k < 1 / TAU ? "near" : "fast" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, X, Y, LG = Math.LN10, L = 296, R = 440, T = 26, B = 184;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [34, 26, 214, 184], [0, 10, 20, 30], [0, 0.5, 1], '<tspan class="it">t</tspan> (s)', '<tspan class="it">S</tspan>', t, 1);
      out.push(f.curve(function (x) { return truth(v.k, x); }, 0, 30, "#1D4ED8", 1));
      out.push(f.curve(function (x) { return reading(v.k, x); }, 0, 30, "#86198F", 2.6));
      out.push(line("", 130, 40, 150, 40, ' stroke-width="1" ' + ink("stroke", "#1D4ED8")), text("lab", 156, 44, vi ? "sự thật" : "truth", "start"));
      out.push(line("", 130, 56, 150, 56, ' stroke-width="2.6" ' + ink("stroke", "#86198F")), text("lab", 156, 60, vi ? "cảm biến" : "sensor", "start"));
      X = function (k) { return L + (R - L) * (Math.log(k) / LG + 2) / 2; };
      Y = function (k) { return B - (B - T) * (Math.log(k) / LG + 2) / 2; };
      [0.01, 0.1, 1].forEach(function (k, j) {
        if (j) out.push(line("grid", X(k), T, X(k), B), line("grid", L, Y(k), R, Y(k)));
        out.push(text("num", X(k), B + 14, t.num(k, 2 - j)), text("num", L - 6, Y(k) + 3.5, t.num(k, 2 - j), "end"));
      });
      out.push(line("axis", L, B, R + 8, B), line("axis", L, B, L, T - 8));
      out.push(text("lab", R + 8, B + 30, '<tspan class="it">k</tspan> (1/s)', "end"), text("lab", L + 6, T - 5, vi ? "hằng số từ phần đuôi (1/s)" : "constant from the tail (1/s)", "start"));
      out.push(line("alt", X(0.2), Y(0.2), X(1), Y(1)));
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", "#86198F") + ' points="' + [[0.01, 0.01], [0.2, 0.2], [1, 0.2]].map(function (q) { return t.f2(X(q[0])) + "," + t.f2(Y(q[1])); }).join(" ") + '"/>');
      out.push(line("ref", X(v.k), B, X(v.k), Y(m.tail)), dot(X(v.k), Y(m.tail), 4.5, "#86198F"));
      return out.join("");
    },
  };
})());
