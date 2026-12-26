/* T1, chapter 10: two flows for each half of an hour, and the content that they make; see figure.yaml. */
chbFigure("tim-flows-by-hand", (function () {
  var W = 460, H = 300, IN = "#1F6FB8", OUT = "#B45309", WATER = "#7C3AED", START = 300, X0 = 46, XM = 201, X1 = 356;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, faint) { return '<line class="axis" x1="' + x1 + '" y1="' + y1.toFixed(1) + '" x2="' + x2 + '" y2="' + y2.toFixed(1) + '" style="stroke-opacity:' + (faint ? 0.2 : 1) + '"/>'; }
  function path(points, colour, width, dash) { return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join(" L") + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + "/>"; }
  function top(q) { return 112 - 84 * q / 10; }
  function low(v) { return 266 - 108 * v / 900; }
  /* The content in one half hour: its corners, with the moment at which the tank runs empty. */
  function half(v, net) {
    var end = v + 30 * net;
    return end < 0 ? { end: 0, dry: true, at: v / -net } : { end: end, dry: false, at: null };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.in1 - v.out1, b = v.in2 - v.out2, one = half(START, a), two = half(one.end, b), say = "plain";
      if (one.dry || two.dry || (one.end === 0 && b < 0)) say = "empty";
      else if (a === 0 && b === 0) say = "still";
      else if (a > 0 && b < 0) say = "peak";
      else if (a < 0 && b > 0) say = "valley";
      else if (a > 0 && b > 0 && v.in2 < v.in1) say = "trick";
      else if (a < 0 && b < 0 && v.in2 > v.in1) say = "mirror";
      return { mid: one.end, end: two.end, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', points = [[X0, low(START)]];
      [0, 5, 10].forEach(function (q) { out += line(X0, top(q), X1, top(q), q) + text(X0 - 6, top(q) + 4, String(q), "end"); });
      [0, 300, 600, 900].forEach(function (c) { out += line(X0, low(c), X1, low(c), c) + text(X0 - 6, low(c) + 4, String(c), "end"); });
      out += line(X0, top(10), X0, top(0)) + line(X0, low(900), X0, low(0)) + line(XM, top(10), XM, low(0), true);
      [[X0, XM, v.in1, v.out1], [XM, X1, v.in2, v.out2]].forEach(function (h) {
        var up = Math.max(h[2], h[3]), net = Math.abs(h[2] - h[3]);
        out += '<rect x="' + h[0] + '" y="' + top(up).toFixed(1) + '" width="' + (h[1] - h[0]) + '" height="' + (84 * net / 10).toFixed(1) + '" fill="' + (h[2] >= h[3] ? WATER : OUT) + '" fill-opacity="0.16"/>';
      });
      out += path([[X0, top(v.in1)], [XM, top(v.in1)], [XM, top(v.in2)], [X1, top(v.in2)]], IN, 2.2);
      out += path([[X0, top(v.out1)], [XM, top(v.out1)], [XM, top(v.out2)], [X1, top(v.out2)]], OUT, 2.2, true);
      [[START, v.in1 - v.out1, X0], [m.mid, v.in2 - v.out2, XM]].forEach(function (h) {
        var s = half(h[0], h[1]);
        if (s.dry) points.push([h[2] + (XM - X0) * s.at / 30, low(0)]);
        points.push([h[2] + XM - X0, low(s.end)]);
      });
      out += path(points, WATER, 2.6);
      [[X0, START], [XM, m.mid], [X1, m.end]].forEach(function (p) { out += '<circle cx="' + p[0] + '" cy="' + low(p[1]).toFixed(1) + '" r="4.5" fill="' + WATER + '"/>'; });
      out += text(8, 16, vi ? "dòng chảy, L/phút" : "flow, L/min", "start") + text(8, 146, vi ? "lượng nước, L" : "content, L", "start");
      /* The two names stand beside the ends of their lines and keep a distance of one line of text. */
      var a = top(v.in2) + 4, b = top(v.out2) + 4, gap = 15 - Math.abs(a - b);
      if (gap > 0) { if (v.in2 >= v.out2) { a -= gap / 2; b += gap / 2; } else { a += gap / 2; b -= gap / 2; } }
      out += text(X1 + 10, a, vi ? "dòng vào" : "in", "start", IN) + text(X1 + 10, b, vi ? "dòng ra" : "out", "start", OUT);
      out += text(XM, low(m.mid) - 10, m.mid.toFixed(0) + " L", "middle", WATER) + text(X1 + 10, low(m.end) + 4, m.end.toFixed(0) + " L", "start", WATER);
      return out + text(X0, 283, "0") + text(XM, 283, "30") + text(X1, 283, "60") + text(X1 + 14, 283, vi ? "phút" : "minutes", "start");
    },
  };
})());
