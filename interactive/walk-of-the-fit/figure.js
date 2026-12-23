/* F5, chapter 5: the plain walk of a fit on 21 points of a decay, from a start that the reader sets. One walk changes k only, the other
   one the height and k. The steps are the ones of examples/F5/cmd/05-walk; see figure.yaml. The still twin is figs/F5/f5-05-far.py. */
chbFigure("walk-of-the-fit", (function () {
  var W = 460, H = 270, BLUE = "#1D4ED8", ORANGE = "#B3471B", TIME = [], READ = [], i;
  for (i = 0; i < 21; i++) { TIME.push(0.2 * i); READ.push(Math.exp(-0.2 * i)); }

  function dot(a, b) { return a.reduce(function (s, x, j) { return s + x * b[j]; }, 0); }
  // what is left of the slopes a when the share that b can do is taken out, and then the step
  function own(a, b, r) { var s = dot(a, b) / dot(b, b), o = a.map(function (x, j) { return x - s * b[j]; }); return dot(o, r) / dot(o, o); }
  function lost(k) { return !(Math.abs(k) < 20); }
  // the places of k after 0, 1, 2 ... steps; both: the height is unknown too
  function walk(k, n, both) {
    var out = [k], a = 1, j, e, b, r, da;
    for (j = 0; j < n && !lost(k); j++) {
      e = TIME.map(function (t) { return Math.exp(-k * t); });
      b = TIME.map(function (t, q) { return -t * a * e[q]; });
      r = READ.map(function (y, q) { return y - a * e[q]; });
      da = both ? own(e, b, r) : 0;
      k += both ? own(b, e, r) : dot(b, r) / dot(b, b);
      a += da;
      out.push(k);
    }
    return out;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick; dx and dy are the decimals of the ticks
  function plane(out, box, xs, ys, xname, yname, dx, dy, t) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, t.num(y, y ? dy : 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, t.num(x, x ? dx : 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    // a curve through points; it breaks where it leaves the plane
    function path(pts, hex, w, extra) {
      var parts = [[]];
      pts.forEach(function (p) {
        if (p[1] >= y0 && p[1] <= y1 && p[0] <= x1) parts[parts.length - 1].push(X(p[0]).toFixed(2) + "," + Y(p[1]).toFixed(2));
        else if (parts[parts.length - 1].length) parts.push([]);
      });
      return parts.map(function (q) { return q.length > 1 ? '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "") + ' points="' + q.join(" ") + '"/>' : ""; }).join("");
    }
    return { X: X, Y: Y, path: path, inside: function (y) { return y >= y0 && y <= y1; } };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = walk(v.start, v.steps, false), two = walk(v.start, v.steps, true), k = one[one.length - 1], q = two[two.length - 1];
      var home = Math.abs(k - 1) < 0.0005, away = lost(q);
      return { k: k, say: !v.steps ? "begin" : home && away ? "one" : home && Math.abs(q - 1) < 0.0005 ? "both" : away ? "lost" : "way" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [40, 26, 420, 222], [0, 5, 10, 15, 20, 25, 30], [-7, -3.5, 0, 3.5, 7], vi ? "bước" : "step", '<tspan class="it">k</tspan> (1/min)', 0, 1, t);
      out.push(line("", f.X(0), f.Y(1), f.X(30), f.Y(1), ' stroke-width="1" stroke-dasharray="4 4" stroke="currentColor" stroke-opacity="0.6"'));
      [[true, ORANGE], [false, BLUE]].forEach(function (w) {
        var places = walk(v.start, v.steps, w[0]).map(function (k, n) { return [n, Math.max(-7, Math.min(7, lost(k) ? 7 : k))]; });
        out.push(f.path(places, w[1], w[0] ? 1.6 : 1.4, w[0] ? ' stroke-dasharray="5 4"' : ""));
        places.forEach(function (p) {
          var x = f.X(p[0]), y = f.Y(p[1]);
          out.push(w[0] ? '<rect ' + ink("fill", w[1]) + ' x="' + (x - 3.6).toFixed(1) + '" y="' + (y - 3.6).toFixed(1) + '" width="7.2" height="7.2"/>'
            : '<circle r="3" ' + ink("fill", w[1]) + ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"/>');
        });
      });
      out.push(text("lab", 414, 192, vi ? "chấm tròn: chỉ k" : "dots: only k", "end", " " + ink("fill", BLUE)));
      out.push(text("lab", 414, 208, vi ? "ô vuông: độ cao và k" : "squares: height and k", "end", " " + ink("fill", ORANGE)));
      return out.join("");
    },
  };
})());
