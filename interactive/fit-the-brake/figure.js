/* P4, chapter 10: one series of 1907 and the law with a brake that the reader sets. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("fit-the-brake", (function () {

  var W = 460, H = 246, A = 0.5637, B = 0.2947, K = 0.0856 / 5, STEP = 0.25;            // series 1, 301.3 °C, minutes
  var READ = [[14.5, 0.0669], [24.5, 0.0985], [34.5, 0.1262], [49.5, 0.1644], [79.5, 0.2093], [99.5, 0.2306], [124.5, 0.2502], [149.5, 0.2619]];
  // x from the law, in steps of 0.25 min (Runge and Kutta), up to 150 min
  function run(ten) {
    function f(x) { return K * (A - x) * Math.sqrt(Math.max(B - x, 0)) / (1 + 2 * x / (ten * Math.max(B - x, 1e-9))); }
    var xs = [0], x = 0, i, a, b, c, d;
    for (i = 0; i < 600; i++) {
      a = f(x); b = f(x + STEP * a / 2); c = f(x + STEP * b / 2); d = f(x + STEP * c);
      x += STEP * (a + 2 * b + 2 * c + d) / 6;
      xs.push(x);
    }
    return xs;
  }

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; name(y) writes a tick of y
  function plane(out, box, xs, ys, xname, yname, name, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, name(y), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, path: function (pts, hex, w, extra) {
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' +
        pts.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>';
    } };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var xs = run(v.ten), side = 0, sum = 0, worst = 0;
      READ.forEach(function (p) {
        var g = 1000 * (xs[Math.round(p[0] / STEP)] - p[1]);
        side += g; sum += g * g; worst = Math.max(worst, Math.abs(g));
      });
      var typical = Math.sqrt(sum / READ.length);
      return { typical: typical, worst: worst, last: xs[600], say: typical < 3 ? "good" : side < 0 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", xs = run(v.ten), pts = [], i, f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [48, 26, 420, 204], [0, 30, 60, 90, 120, 150], [0, 0.1, 0.2, 0.3], '<tspan class="it">t</tspan> (min)', '<tspan class="it">x</tspan>',
        function (y) { return t.num(y, y ? 1 : 0); }, t);
      for (i = 0; i <= 600; i += 6) pts.push([i * STEP, xs[i]]);
      out.push(f.path(pts, "#1D4ED8", 2));
      READ.forEach(function (p) { out.push('<circle r="4" ' + ink("fill", "#B45309") + ' cx="' + t.f2(f.X(p[0])) + '" cy="' + t.f2(f.Y(p[1])) + '"/>'); });
      out.push(text("lab", 414, 176, vi ? "điểm: đo năm 1907" : "points: measured in 1907", "end"), text("lab", 414, 192, vi ? "đường: định luật" : "line: the law", "end"));
      return out.join("");
    },
  };
})());
