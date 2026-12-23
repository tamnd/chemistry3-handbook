/* P4, chapter 1: the distance of two points on a curve, and the two errors of their slope; see figure.yaml. The colours are those
   of the volume (figs/P4/_p4.py). */
chbFigure("choose-the-distance", (function () {

  var W = 460, H = 226, K = 0.1, T = 10, A = 0.5;                                // 1/min, min, percent; invented
  function s(t) { return 100 * Math.exp(-K * t); }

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
  function bar(out, y, v, k, name, hex, t, digits, unit) {
    out.push('<rect x="300" y="' + (y - 9) + '" width="' + t.f2(k * v) + '" height="18" stroke-width="1" fill-opacity="0.35" ' + ink("stroke", hex) + ' fill="' + hex + '"/>');
    out.push(text("lab", 293, y + 4, name, "end"), text("lab", 300 + k * v + 6, y + 4, t.num(v, digits) + (unit || ""), "start"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = K * v.h, jumps = A / (Math.SQRT2 * x), bend = 100 * ((Math.exp(x) - Math.exp(-x)) / (2 * x) - 1);
      return { jumps: jumps, bend: bend, both: Math.sqrt(jumps * jumps + bend * bend), say: v.h < 2 ? "near" : v.h > 3 ? "far" : "good" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, a = T - v.h, b = T + v.h, slope = (s(b) - s(a)) / (2 * v.h), mid = (s(a) + s(b)) / 2, g = Math.max(7, v.h + 1), k = 8;
      g = Math.min(g, -mid / slope, T);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 206, 184], [0, 5, 10, 15, 20], [0, 25, 50, 75, 100], '<tspan class="it">t</tspan> (min)', '<tspan class="it">S</tspan>', t);
      out.push(f.curve(s, 0, 20, "#1D4ED8", 1.8));
      out.push(line("ref", f.X(a), f.Y(0), f.X(a), f.Y(s(a))), line("ref", f.X(b), f.Y(0), f.X(b), f.Y(s(b))));
      out.push(line("", f.X(T - g), f.Y(mid - g * slope), f.X(T + g), f.Y(mid + g * slope), ' stroke-width="1.6" ' + ink("stroke", "#86198F")));
      out.push(dot(f.X(a), f.Y(s(a)), 4, "#86198F"), dot(f.X(b), f.Y(s(b)), 4, "#86198F"));
      out.push(text("lab", 236, 38, vi ? "sai số của độ dốc" : "error of the slope", "start"));
      bar(out, 72, m.jumps, k, vi ? "nhảy số" : "jumps", "#86198F", t, 1, " %");
      bar(out, 110, m.bend, k, vi ? "độ cong" : "bend", "#0F6868", t, 1, " %");
      bar(out, 148, m.both, k, vi ? "cả hai" : "both", "#6B7280", t, 1, " %");
      out.push(line("axis", 300, 54, 300, 166));
      return out.join("");
    },
  };
})());
