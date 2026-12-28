/* P8, chapter 9: a disc against a bag; see figure.yaml. */
chbFigure("pck-edge-or-bend", (function () {
  var W = 460, H = 310, X0 = 48, X1 = 440, Y0 = 266, Y1 = 92, TOP = 1900, CURVE = "#1864AB", EDGE = "#C2410C", HEAD = "#BE123C";
  var STIFF = 20, KT = 4.1;                    /* the stiffness in kT, and kT in pN nm */
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(x) { return X0 + (X1 - X0) * x; }
  function Y(e) { return Y0 - (Y0 - Y1) * e / TOP; }
  function energy(v, x) { return 8 * Math.PI * STIFF * x + 2 * Math.PI * v.size * v.edge / KT * Math.sqrt(Math.max(0, 1 - x)); }
  /* The sheet from the side, bent as far as x, with its lowest place at cx, cy. */
  function sheet(cx, cy, size, x) {
    var s = 1.7 * size, path = [], k, a, r, q, ends;
    if (x < 1e-6) { path = [[cx - s, cy], [cx + s, cy]]; } else {
      r = s / (2 * Math.sqrt(x)); a = Math.acos(1 - 2 * x);
      for (k = 0; k <= 40; k++) { q = -a + 2 * a * k / 40; path.push([cx + r * Math.sin(q), cy - r * (1 - Math.cos(q))]); }
    }
    ends = x < 0.999 ? [path[0], path[path.length - 1]] : [];
    return '<path d="M' + path.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join(" L") + '" fill="none" stroke="' + HEAD + '" stroke-width="4"/>' +
      ends.map(function (p) { return '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="4" fill="' + EDGE + '"/>'; }).join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = v.edge / KT, r1 = 4 * STIFF / one, bend = 8 * Math.PI * STIFF;
      return { flat: 2 * Math.PI * v.size * one, bag: bend, equal: r1, hill: v.size < 2 * r1 ? bend * Math.pow(1 - v.size / (2 * r1), 2) : 0,
        say: v.size < r1 ? "open" : v.size < 2 * r1 ? "hill" : "runs" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', path = [], k, x, best = 0, high = -1;
      [[0, 88], [0.35, 178], [0.75, 296], [1, 402]].forEach(function (p) { out += sheet(p[1], 72, v.size, p[0]); });
      out += text(8, 18, vi ? "năng lượng, kT" : "energy, kT", "start") + text(X1, 18, vi ? "tính theo mô hình" : "computed from a model", "end");
      [0, 500, 1000, 1500].forEach(function (e) { out += line(X0, Y(e), X1, Y(e), "stroke-opacity:" + (e ? 0.2 : 1)) + text(X0 - 6, Y(e) + 4, String(e), "end"); });
      out += line(X0, Y1, X0, Y0);
      for (k = 0; k <= 200; k++) { x = 1 - Math.pow(1 - k / 200, 2); path.push(X(x).toFixed(1) + " " + Y(energy(v, x)).toFixed(1)); if (energy(v, x) > high) { high = energy(v, x); best = x; } }
      out += line(X0, Y(m.flat), X1, Y(m.flat), "stroke-dasharray:4 3;stroke-opacity:0.6");
      out += '<path d="M' + path.join(" L") + '" fill="none" stroke="' + CURVE + '" stroke-width="2.6"/>';
      out += '<circle cx="' + X0 + '" cy="' + Y(m.flat).toFixed(1) + '" r="5" fill="' + EDGE + '"/><circle cx="' + X1 + '" cy="' + Y(m.bag).toFixed(1) + '" r="5" fill="' + HEAD + '"/>';
      if (m.hill > 8) out += line(X(best), Y(m.flat), X(best), Y(high), "stroke:" + EDGE + ";stroke-width:2") + text(Math.min(X(best), 428), Y(high) - 7, (vi ? "đồi " : "hill ") + t.num(m.hill, 0), "middle", EDGE);
      return out + text(X0, Y0 + 18, vi ? "đĩa phẳng" : "flat disc", "start") + text(X1, Y0 + 18, vi ? "túi kín" : "closed bag", "end") + text((X0 + X1) / 2, Y0 + 36, vi ? "đường đi từ đĩa đến túi" : "the way from the disc to the bag");
    },
  };
})());
