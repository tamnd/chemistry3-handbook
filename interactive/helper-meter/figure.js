/* P4, chapter 11: how fast A = B nears its end with more or less of a helper. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("helper-meter", (function () {

  var W = 460, H = 246, K0 = 0.0125, END = 80;            // K0: both directions together without a helper, 1/s
  function share(m, t) { return END * (1 - Math.exp(-K0 * (1 + m) * t)); }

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
      var k = K0 * (1 + v.more);
      return { half: Math.log(2) / k, minute: share(v.more, 60), end: END, share: 100 * v.more / (1 + v.more), say: v.more === 0 ? "none" : v.more < 6 ? "some" : "much" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [44, 26, 420, 204], [0, 50, 100, 150, 200, 250], [0, 20, 40, 60, 80, 100], '<tspan class="it">t</tspan> (s)', "B (%)",
        function (y) { return t.num(y, 0); }, t);
      function pts(more) { var p = [], i; for (i = 0; i <= 250; i += 2) p.push([i, share(more, i)]); return p; }
      out.push(line("alt", f.X(0), f.Y(END), f.X(250), f.Y(END)));
      out.push(f.path(pts(0), "#4B5563", 1.6, ' stroke-dasharray="5 4"'));
      out.push(f.path(pts(v.more), "#0F766E", 2.4));
      out.push(text("lab", 414, f.Y(END) - 6, vi ? "điểm cuối, cho mọi đường" : "the end, for each curve", "end"), text("lab", f.X(120), f.Y(50) + 8, vi ? "không có chất giúp việc" : "no helper", "start"));
      return out.join("");
    },
  };
})());
