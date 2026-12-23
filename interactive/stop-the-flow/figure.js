/* P4, chapter 13: a record that begins after a dead time, with noise, and the constant that a fit takes from it. See figure.yaml. The colours are
   those of the volume (figs/P4/_p4.py). */
chbFigure("stop-the-flow", (function () {

  var W = 460, H = 266;
  var NOISE = [0.6, -1.1, 0.3, 1.2, -0.5, -0.9, 0.8, 0.2, -1.3, 0.7, 1.0, -0.4];           // percent of the start, invented

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; d digits for x
  function plane(out, box, xs, ys, xname, yname, d, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, d))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 13, yname, "start"));
    return { X: X, Y: Y, path: function (pts, hex, w, extra) {
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' +
        pts.map(function (p) { return t.f2(X(p[0])) + "," + t.f2(Y(p[1])); }).join(" ") + '"/>';
    } };
  }

  function points(k, dead) {                                                              // age in ms and part of the start in percent
    return NOISE.map(function (n, i) { var x = i * 3 / 11; return [dead + 1000 * x / k, 100 * Math.exp(-k * dead / 1000 - x) + n, x]; });
  }
  function slope(pts) {
    var p = pts.filter(function (q) { return q[1] > 0; }).map(function (q) { return [q[2], Math.log(q[1] / 100), q[1] * q[1] / 1e4]; }), w = 0, mx = 0, my = 0, a = 0, b = 0;
    p.forEach(function (q) { w += q[2]; mx += q[0] * q[2]; my += q[1] * q[2]; });
    mx /= w; my /= w;
    p.forEach(function (q) { a += q[2] * (q[0] - mx) * (q[1] - my); b += q[2] * (q[0] - mx) * (q[0] - mx); });
    return -a / b;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.power), first = Math.exp(-k * v.dead / 1000);
      return { k: k, first: 100 * first, fit: k * slope(points(k, v.dead)), say: first >= 0.5 ? "good" : first >= 0.05 ? "tail" : "late" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", need = v.dead + 3000 / m.k, unit = Math.pow(10, Math.floor(Math.log(need / 4) / Math.LN10)), step, n, xs = [], i, f, pts = [], seen = [];
      step = [1, 2, 5, 10].map(function (a) { return a * unit; }).filter(function (a) { return a * 5 >= need; })[0];
      n = Math.ceil(need / step - 1e-9);
      for (i = 0; i <= n; i++) { xs.push(i * step); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [52, 36, 430, 222], xs, [0, 25, 50, 75, 100], vi ? "tuổi của hỗn hợp (ms)" : "age of the mixture (ms)", vi ? "còn lại (%)" : "left (%)", step < 0.1 ? 2 : step < 1 ? 1 : 0, t);
      out.push('<rect fill="#888" fill-opacity="0.2" x="' + t.f2(f.X(0)) + '" y="36" width="' + t.f2(f.X(v.dead) - f.X(0)) + '" height="186"/>');
      for (i = 0; i <= 200; i++) {
        var x = xs[n] * i / 200, y = 100 * Math.exp(-m.k * x / 1000);
        if (x <= v.dead) { pts.push([x, y]); } else { seen.push([x, y]); }
      }
      out.push(f.path(pts, "#86198F", 1.4, ' stroke-dasharray="5 4"'));
      out.push(f.path(seen, "#86198F", 1.8));
      points(m.k, v.dead).forEach(function (p) { out.push('<circle r="3.2" fill="none" stroke-width="1.5" style="stroke:var(--ink, #1a1a1a)" cx="' + t.f2(f.X(p[0])) + '" cy="' + t.f2(f.Y(p[1])) + '"/>'); });
      out.push(text("lab", 426, 52, vi ? "xám: trước lần nhìn đầu tiên" : "grey: before the first look", "end"));
      return out.join("");
    },
  };
})());
