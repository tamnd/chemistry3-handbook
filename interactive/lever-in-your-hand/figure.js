/* P4, chapter 5: the line of 1921, tilted about the middle of its points; see figure.yaml. Warm is red, cold is blue, the law is green and
   what is ready is purple, as in figs/P4/_p4_05.py. */
chbFigure("lever-in-your-hand", (function () {

  var W = 460, H = 226, R = 8.314462618, E0 = 103.58902, YM = -7.727717;           // the fit of the five constants
  var P = [2.957267, 3.047387, 3.143171, 3.245173, 3.354016], KS = [4.867e-3, 1.5e-3, 4.983e-4, 1.347e-4, 3.383e-5], XM = 3.149403;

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
      var b = v.d * 1000 / R / 1000;
      return { fac: Math.exp(b * XM), off: 100 * (Math.exp(Math.abs(b) * (P[4] - XM)) - 1), e: E0 + v.d, say: v.d === 0 ? "fit" : Math.abs(v.d) <= 1 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f;
      function ln(e, x) { return YM - e * 1000 / R / 1000 * (x - XM); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 270, 184], [0, 1, 2, 3, 4], [-20, -10, 0, 10, 20, 30, 40], '1000/<tspan class="it">T</tspan> (K<tspan dy="-4" font-size="8">−1</tspan><tspan dy="4">)</tspan>', 'ln <tspan class="it">k</tspan>', t);
      out.push(line("", f.X(0), f.Y(ln(E0, 0)), f.X(3.7), f.Y(ln(E0, 3.7)), ' stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", "#0F6868")));
      out.push(line("", f.X(0), f.Y(ln(m.e, 0)), f.X(3.7), f.Y(ln(m.e, 3.7)), ' stroke-width="1.8" ' + ink("stroke", "#86198F")));
      P.forEach(function (p, i) { out.push(dot(f.X(p), f.Y(Math.log(KS[i])), 2.6, "#334155")); });
      out.push('<circle fill="none" r="7" stroke-width="1.2" ' + ink("stroke", "#86198F") + ' cx="' + f.X(XM).toFixed(1) + '" cy="' + f.Y(YM).toFixed(1) + '"/>');
      out.push(dot(f.X(0), f.Y(ln(m.e, 0)), 4, "#86198F"));
      out.push(text("num", 300, 62, vi ? "ở điểm ngoài cùng" : "at the outer points", "start"), text("lab", 300, 80, (vi ? "lệch đến " : "up to ") + t.num(m.off, 0) + " %" + (vi ? "" : " off"), "start"));
      out.push(text("num", 300, 122, vi ? "ở mép trái" : "at the left edge", "start"), text("lab", 300, 140, vi ? '<tspan class="it">A</tspan> bằng ' + t.num(m.fac, 2) + " lần" : '<tspan class="it">A</tspan> times ' + t.num(m.fac, 2), "start"));
      return out.join("");
    },
  };
})());
