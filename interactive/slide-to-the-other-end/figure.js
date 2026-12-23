/* P4, chapter 15: one glass on the curve of the whole law, with the peroxide and the iodide that the reader chooses; see figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("slide-to-the-other-end", (function () {

  var W = 460, H = 226;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex, extra) { return '<circle r="' + r.toFixed(2) + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"' + (extra || "") + "/>"; }
  // a plane with axes: box = [left, top, right, bottom], x and y from the first to the last tick
  function plane(out, box, xs, ys, xname, yname, t, digits, xn, yn) {
    var x0 = xs[0], x1 = xs[xs.length - 1], y0 = ys[0], y1 = ys[ys.length - 1];
    function X(x) { return box[0] + (box[2] - box[0]) * (x - x0) / (x1 - x0); }
    function Y(y) { return box[3] - (box[3] - box[1]) * (y - y0) / (y1 - y0); }
    ys.forEach(function (y) { if (y !== y0) out.push(line("grid", box[0], Y(y), box[2], Y(y))); out.push(text("num", box[0] - 6, Y(y) + 3.5, yn ? yn(y) : t.num(y, digits || 0), "end")); });
    xs.forEach(function (x) { if (x !== x0) out.push(line("grid", X(x), box[1], X(x), box[3])); out.push(text("num", X(x), box[3] + 14, xn ? xn(x) : t.num(x, 0))); });
    out.push(line("axis", box[0], box[3], box[2] + 8, box[3]), line("axis", box[0], box[3], box[0], box[1] - 8));
    out.push(text("lab", box[2] + 8, box[3] + 30, xname, "end"), text("lab", box[0] + 6, box[1] - 5, yname, "start"));
    return { X: X, Y: Y, curve: function (f, a, b, hex, w) {
      var pts = [], i, x;
      for (i = 0; i <= 120; i++) { x = a + (b - a) * i / 120; pts.push(t.f2(X(x)) + "," + t.f2(Y(f(x)))); }
      return '<polyline fill="none" stroke-width="' + w + '" ' + ink("stroke", hex) + ' points="' + pts.join(" ") + '"/>';
    } };
  }
  function box(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + Math.max(0, w).toFixed(2) + '" height="' + Math.max(0, h).toFixed(2) + '" fill-opacity="' + o + '" ' + ink("fill", hex) + "/>"; }
  // the rate with k2 = k3 = k4 = 1, for the logarithms of the peroxide and of the iodide
  function rate(p, i) { var P = Math.pow(10, p), I = Math.pow(10, i); return I * I * P / (I + P); }
  function model(v) {
    var x = Math.pow(10, v.p - v.i), back = x / (1 + x);
    return { back: 100 * back, op: 1 - back, oi: 1 + back, rate: rate(v.p, v.i), say: v.p - v.i <= -1 ? "first" : v.p - v.i >= 1 ? "second" : "middle" };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: model,
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      var f = plane(out, [46, 26, 270, 184], [-2, -1, 0, 1, 2], [-4, -2, 0, 2], "log [H₂O₂]", vi ? "log tốc độ" : "log of the rate", t);
      function lg(p) { return Math.log(rate(p, v.i)) / Math.LN10; }
      out.push(f.curve(lg, -2, 2, "#86198F", 2.2), line("ref", f.X(v.p), f.Y(-4), f.X(v.p), f.Y(lg(v.p))), dot(f.X(v.p), f.Y(lg(v.p)), 4.4, "#86198F"));
      out.push(text("lab", 310, 40, vi ? "trong 100 phân tử HOI" : "of 100 molecules of HOI", "start"));
      out.push(box(310, 52, 130 * (1 - m.back / 100), 22, "#0F6868", 0.55), box(310 + 130 * (1 - m.back / 100), 52, 130 * m.back / 100, 22, "#BE123C", 0.55));
      out.push(text("lab", 310, 92, (vi ? "đi tới " : "forward ") + t.num(100 - m.back, 0), "start", " " + ink("fill", "#0F6868")), text("lab", 440, 92, (vi ? "quay lại " : "back ") + t.num(m.back, 0), "end", " " + ink("fill", "#BE123C")));
      [["H₂O₂", m.op, "#1D4ED8", 134], ["I⁻", m.oi, "#B45309", 168]].forEach(function (r) {
        out.push(box(310, r[3], 44 * r[1], 14, r[2], 0.55), line("axis", 310, r[3] - 3, 310, r[3] + 17), text("num", 316 + 44 * r[1], r[3] + 11, r[0] + ": " + t.num(r[1], 2), "start"));
      });
      out.push(text("lab", 310, 124, vi ? "bậc theo" : "order in", "start"));
      return out.join("");
    },
  };
})());
