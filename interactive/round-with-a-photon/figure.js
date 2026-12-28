/* P9, chapter 13: the ruthenium ion goes around, station after station, and the flask climbs. The partners A and D are invented; see figure.yaml. */
chbFigure("round-with-a-photon", (function () {
  var W = 460, H = 310, BLUE = "#1D4ED8", CAT = "#C2410C", GIVER = "#9A6B00", TAKER = "#0E7490", DONE = "#15803D", GREY = "#6B7280";
  var AT = [[120, 70], [190, 210], [50, 210]], NAME = ["Ru\u00b2\u207a", "Ru\u00b2\u207a*", "Ru\u00b3\u207a"], HEIGHT = [0, 2.1, 1.89, 1.5];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function disc(x, y, r, color, k, s) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="fill:' + ink(color) + ";fill-opacity:" + k + ";stroke:" + ink(color) + ';stroke-width:1.8"/>' + (s ? text("lab", x, y + 5, s) : ""); }
  function arrow(x0, y0, x1, y1, color, w) {
    var l = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), u = (x1 - x0) / l, v = (y1 - y0) / l, a = x1 - 10 * u, b = y1 - 10 * v;
    return '<path d="M' + x0.toFixed(1) + " " + y0.toFixed(1) + "L" + a.toFixed(1) + " " + b.toFixed(1) + '" style="fill:none;stroke:' + ink(color) + ";stroke-width:" + w + '"/><path d="M' + (a - 5 * v).toFixed(1) + " " + (b + 5 * u).toFixed(1) + "L" + x1.toFixed(1) + " " + y1.toFixed(1) + "L" + (a + 5 * v).toFixed(1) + " " + (b - 5 * u).toFixed(1) + 'z" style="fill:' + ink(color) + '"/>';
  }
  function Y(h) { return 262 - 88 * h; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.light) === 2 ? 0 : Math.round(v.step), k = n % 3;
      return { photons: Math.ceil(n / 3), moved: Math.floor(n / 3), height: n > 0 && k === 0 ? 1.5 : HEIGHT[k], say: Math.round(v.light) === 2 ? "dark" : n === 0 ? "rest" : ["back", "excited", "gave"][k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.light) === 2 ? 0 : Math.round(v.step), k = n % 3, on = n > 0 && k === 0 ? 3 : k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += arrow(140, 100, 176, 178, BLUE, on === 1 ? 4 : 1.4) + arrow(156, 210, 86, 210, TAKER, on === 2 ? 4 : 1.4) + arrow(64, 178, 100, 100, GIVER, on === 3 ? 4 : 1.4);
      out += text("lab", 168, 128, "photon", "start", BLUE) + text("lab", 120, 240, "A \u2192 A\u207b", "middle", TAKER) + text("lab", 70, 128, "D \u2192 D\u207a", "end", GIVER);
      AT.forEach(function (p, j) { out += disc(p[0], p[1], 27, CAT, j === k ? 0.55 : 0.08, NAME[j]); });
      out += '<path d="M276 40V270H452" class="axis" style="fill:none"/>';
      [0, 1, 2].forEach(function (g) { out += '<line class="axis" x1="271" x2="276" y1="' + Y(g) + '" y2="' + Y(g) + '"/>' + text("num", 267, Y(g) + 4, String(g), "end"); });
      out += text("lab", 276, 28, vi ? "V cho m\u1ed9t electron" : "V for one electron", "start");
      [["#1F2328", 0], [BLUE, 1], [CAT, 2], [DONE, 3]].forEach(function (q) {
        var x = 286 + 42 * q[1], y = Y(HEIGHT[q[1]]), here = q[1] === on;
        out += '<line x1="' + x + '" x2="' + (x + 34) + '" y1="' + y.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke:' + ink(q[0]) + ";stroke-width:" + (here ? 7 : 2.5) + ";opacity:" + (q[1] <= on ? 1 : 0.3) + '"/>';
      });
      if (on > 0) out += arrow(322, Y(0), 322, Y(2.1) + 2, BLUE, 2.4);
      out += text("num", 452, Y(1.5) + 22, on === 3 ? "1.50" : "", "end", DONE);
      return out + text("lab", 120, 290, (vi ? "\u0111\u00e3 chuy\u1ec3n: " : "carried over: ") + m.moved);
    }
  };
})());
