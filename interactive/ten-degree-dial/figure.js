/* P4, chapter 5: the factor for ten degrees more; see figure.yaml. Warm is red, cold is blue, the law is green and
   what is ready is purple, as in figs/P4/_p4_05.py. */
chbFigure("ten-degree-dial", (function () {

  var W = 460, H = 226, R = 8.314462618, Z = 273.15;
  function factor(e, a, b) { return Math.exp(e * 1000 / R * (1 / (a + Z) - 1 / (b + Z))); }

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

  // the part of a curve that stays between y0 and y1
  function cut(p, f, a, b, y0, y1, hex, w) {
    var pts = [], i, x, y;
    for (i = 0; i <= 200; i++) { x = a + (b - a) * i / 200; y = f(x); if (y >= y0 && y <= y1) pts.push([p.X(x), p.Y(y)]); }
    return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.map(function (q) { return q[0].toFixed(1) + "," + q[1].toFixed(1); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = factor(v.e, v.t, v.t + 10);
      return { f: f, say: f < 1.95 ? "below" : f > 2.05 ? "above" : "two" };
    },
    draw: function (v, m, t) {
      var out = [], s = Math.max(0, 10 * Math.floor(v.t / 10) - 20), xs = [], i, f, top = m.f > 5.5 ? 10 : 6, k = 118 / Math.max(m.f, 2.4), x;
      for (i = 0; i <= 6; i++) xs.push(s + 10 * i);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [34, 30, 246, 184], xs, top > 6 ? [0, 2, 4, 6, 8, 10] : [0, 2, 4, 6], '<tspan class="it">t</tspan> (°C)', '<tspan class="it">k</tspan>/<tspan class="it">k</tspan>(<tspan class="it">t</tspan>)', t);
      out.push('<rect x="' + f.X(v.t).toFixed(1) + '" y="30" width="' + (f.X(v.t + 10) - f.X(v.t)).toFixed(1) + '" height="154" fill="#0F6868" fill-opacity="0.12"/>');
      out.push(cut(f, function (u) { return factor(v.e, v.t, u); }, s, s + 60, 0, top, "#0F6868", 1.8));
      out.push(line("", f.X(v.t), f.Y(0), f.X(v.t), f.Y(1), ' stroke-width="1.5" ' + ink("stroke", "#1D4ED8")), line("", f.X(v.t + 10), f.Y(0), f.X(v.t + 10), f.Y(m.f), ' stroke-width="1.5" ' + ink("stroke", "#BE123C")));
      out.push(dot(f.X(v.t), f.Y(1), 4, "#1D4ED8"), dot(f.X(v.t + 10), f.Y(m.f), 4, "#BE123C"));
      [[318, 1, "#1D4ED8", v.t, "1"], [382, m.f, "#BE123C", v.t + 10, t.num(m.f, 2)]].forEach(function (b) {
        x = b[0];
        out.push('<rect x="' + x + '" y="' + (184 - k * b[1]).toFixed(1) + '" width="44" height="' + (k * b[1]).toFixed(1) + '" fill="' + b[2] + '" fill-opacity="0.45" stroke-width="1" ' + ink("stroke", b[2]) + "/>");
        out.push(text("lab", x + 22, 178 - k * b[1], b[4]), text("num", x + 22, 198, t.num(b[3], 0) + " °C"));
      });
      out.push(line("axis", 306, 184, 438, 184));
      return out.join("");
    },
  };
})());
