/* P4, chapter 2: A with m times as much B, and the true order one beside it; see figure.yaml. The colours are those of the volume
   (figs/P4/_p4.py). */
chbFigure("excess-slider", (function () {

  var W = 460, H = 236, A = "#1D4ED8", B = "#86198F";
  function scarce(m, x) { return m === 1 ? 1 / (1 + x) : (m - 1) / (m * Math.exp((1 - 1 / m) * x) - 1); }
  // the slope of the line through ln A until a quarter is left: 200 points at equal steps of time
  function slope(m) {
    var last = m === 1 ? 3 : Math.log((m - 0.75) / 0.25 / m) / (1 - 1 / m), i, x, y, sx = 0, sy = 0, sxx = 0, sxy = 0, n = 200;
    for (i = 0; i < n; i++) { x = last * i / (n - 1); y = Math.log(scarce(m, x)); sx += x; sy += y; sxx += x * x; sxy += x * y; }
    return -(n * sxy - sx * sy) / (n * sxx - sx * sx);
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
      var read = slope(v.m);
      return { left: 100 * (1 - 1 / v.m), read: read, low: 100 * (1 - read), rule: 50 / v.m, say: v.m === 1 ? "equal" : v.m < 10 ? "small" : v.m < 50 ? "ten" : "large" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 270, 190], [0, 1, 2, 3, 4, 5], [0, 25, 50, 75, 100], vi ? "thời gian (1/(k[B]₀))" : "time (1/(k[B]₀))", vi ? "A còn lại (%)" : "left of A (%)", t);
      out.push(f.curve(function (x) { return 100 * scarce(v.m, x); }, 0, 5, A, 2.8));
      out.push(f.curve(function (x) { return 100 * Math.exp(-x); }, 0, 5, "#4B5563", 0.9));
      out.push(text("lab", 372, 60, vi ? "B còn lại lúc cuối" : "left of B at the end", "middle", " " + ink("fill", B)));
      out.push('<rect x="302" y="72" width="140" height="20" fill="none" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>");
      out.push('<rect x="302" y="72" width="' + t.f2(1.4 * m.left) + '" height="20" stroke-width="1" fill-opacity="0.4" ' + ink("stroke", B) + ' fill="' + B + '"/>');
      out.push(text("lab", 372, 110, t.num(m.left, m.left > 98 ? 1 : 0) + " %", "middle"));
      out.push(text("lab", 372, 150, vi ? "hằng số đọc được" : "the constant that you read", "middle", " " + ink("fill", A)));
      out.push(text("lab", 372, 168, t.num(m.read, 3) + " × k[B]₀", "middle"));
      return out.join("");
    },
  };
})());
