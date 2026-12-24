/* P4, chapter 5: the energies of a warm crowd, and the two means; see figure.yaml. Warm is red, cold is blue, the law is green and
   what is ready is purple, as in figs/P4/_p4_05.py. */
chbFigure("move-the-crowd", (function () {

  var W = 460, H = 226, R = 8.314462618;
  function p(e, rt) { return Math.exp(-e / rt) / rt; }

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
      var rt = R * v.t / 1000, s = 100 * Math.exp(-v.e / rt);
      return { all: rt, react: v.e + rt, share: s, gap: v.e, say: s < 1 ? "few" : s < 10 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", f, i, e, pts, y = 0.2;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      f = plane(out, [38, 26, 286, 184], [0, 10, 20, 30, 40], [0, 0.1, 0.2, 0.3, 0.4], (vi ? "năng lượng" : "energy") + " (kJ/mol)", vi ? "phần trên mỗi kJ/mol" : "share per kJ/mol", t, 1);
      pts = [f.X(v.e).toFixed(1) + "," + f.Y(0).toFixed(1)];
      for (i = 0; i <= 80; i++) { e = v.e + (40 - v.e) * i / 80; pts.push(f.X(e).toFixed(1) + "," + f.Y(p(e, m.all)).toFixed(1)); }
      pts.push(f.X(40).toFixed(1) + "," + f.Y(0).toFixed(1));
      out.push('<polygon fill="#86198F" fill-opacity="0.45" points="' + pts.join(" ") + '"/>');
      out.push(f.curve(function (u) { return p(u, R * 0.3); }, 0, 40, "#1D4ED8", 0.9), f.curve(function (u) { return p(u, m.all); }, 0, 40, "#BE123C", 1.9));
      out.push(line("ref", f.X(v.e), f.Y(0), f.X(v.e), f.Y(0.13)), text("num", f.X(v.e) + 4, f.Y(0.12), vi ? "giới hạn" : "limit", "start"));
      out.push(line("", f.X(m.all), f.Y(0), f.X(m.all), f.Y(y), ' stroke-width="1.2" ' + ink("stroke", "#BE123C")), line("", f.X(m.react), f.Y(0), f.X(m.react), f.Y(y), ' stroke-width="1.2" ' + ink("stroke", "#86198F")));
      out.push(line("", f.X(m.all), f.Y(y), f.X(m.react), f.Y(y), ' stroke-width="1.4" ' + ink("stroke", "#334155")), text("lab", (f.X(m.all) + f.X(m.react)) / 2, f.Y(y) - 5, t.num(m.gap, 0) + " kJ/mol"));
      [[60, vi ? "trung bình của tất cả" : "mean of all", t.num(m.all, 1) + " kJ/mol"], [106, vi ? "trung bình của phân tử phản ứng" : "mean of those that react", t.num(m.react, 1) + " kJ/mol"], [152, vi ? "phần đã sẵn sàng" : "share that is ready", t.num(m.share, m.share < 0.1 ? 3 : m.share < 1 ? 2 : 1) + " %"]].forEach(function (b) {
        out.push(text("num", 306, b[0], b[1], "start"), text("lab", 306, b[0] + 17, b[2], "start"));
      });
      return out.join("");
    },
  };
})());
