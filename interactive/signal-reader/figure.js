/* P4, chapter 1: one reaction A to 2 B and three instruments; see figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("signal-reader", (function () {

  var W = 420, H = 256, K = 0.1, COL = ["#1D4ED8", "#B45309", "#0F6868"];       // 1/min, invented
  function left(t) { return Math.exp(-K * t); }
  function signal(i, t) { return i === 0 ? 0.8 * left(t) : i === 1 ? 40 * (2 - left(t)) : 59.16 * Math.log(left(t)) / Math.LN10; }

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
    model: function (v) { return { signal: signal(v.tool - 1, v.t), left: 100 * left(v.t), say: ["colour", "pressure", "voltage"][v.tool - 1] }; },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i = v.tool - 1, f, w;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [44, 26, 386, 164], [0, 5, 10, 15, 20], [[0, 0.2, 0.4, 0.6, 0.8], [0, 20, 40, 60, 80], [-60, -40, -20, 0]][i], '<tspan class="it">t</tspan> (min)',
        ['<tspan class="it">A</tspan>', '<tspan class="it">P</tspan> (kPa)', '\u0394<tspan class="it">E</tspan> (mV)'][i], t, i === 0 ? 1 : 0);
      out.push(f.curve(function (x) { return signal(i, x); }, 0, 20, COL[i], 2));
      out.push(line("ref", f.X(v.t), f.Y(i === 2 ? -60 : 0), f.X(v.t), f.Y(m.signal)), dot(f.X(v.t), f.Y(m.signal), 4, COL[i]));
      w = 200;
      out.push(text("lab", 122, 226, vi ? "còn lại" : "still to come", "end"));
      out.push('<rect x="130" y="213" width="' + w + '" height="18" fill="none" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>");
      out.push('<rect x="130" y="213" width="' + t.f2(w * m.left / 100) + '" height="18" fill-opacity="0.45" fill="#1D4ED8"/>');
      out.push(text("lab", 338, 226, t.num(m.left, 0) + " %", "start"));
      return out.join("");
    },
  };
})());
