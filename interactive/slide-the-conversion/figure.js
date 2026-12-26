/* M1, chapter 4: 200 units, the links between them and the mean length. The still twin is figs/M1/m1-04-length-against-conversion.py. */
chbFigure("slide-the-conversion", (function () {
  var W = 440, H = 300, N = 200, WIDE = 20, X0 = 40, Y0 = 254, UX = 1.42, UY = 1.08, GX = 226, GY = 44, STEP = 10.4, DOWN = 20.5;
  var BLUE = "#1D4ED8", TEAL = "#0F766E", GREY = "#6B7280", ORDER = [];
  (function () {                                             // the pairs that join, one after the other, from a fixed start
    var now = 1234, left, i, j;
    function draw(n) { now = (now * 16807) % 2147483647; return now % n; }
    for (left = N; left > 1; left--) {
      i = draw(left);
      j = draw(left - 1);
      ORDER.push([i, j >= i ? j + 1 : j]);
    }
  })();
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function chains(links) {
    var all = [], k, a, b;
    for (k = 0; k < N; k++) all.push(1);
    for (k = 0; k < links; k++) {
      a = Math.min(ORDER[k][0], ORDER[k][1]);
      b = Math.max(ORDER[k][0], ORDER[k][1]);
      all[a] += all[b];
      all.splice(b, 1);
    }
    return all.sort(function (p, q) { return q - p; });
  }
  function cell(k) {                                         // unit k of the crowd, on a path that turns at the end of each row
    var row = Math.floor(k / WIDE), col = k % WIDE;
    return [GX + STEP * (row % 2 ? WIDE - 1 - col : col), GY + DOWN * row];
  }
  function at(p, x) { return [X0 + UX * p, Y0 - UY * x]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var links = Math.round(N * v.done / 100), left = N - links;
      return { left: left, mean: N / left, longest: chains(links)[0], say: links === 0 ? "start" : left === 1 ? "one" : v.done < 90 ? "short" : "wall" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], bonds = [], p, k = 0, q, r;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + UX * 100 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="32"/>');
      [0, 20, 40, 60, 80, 100].forEach(function (x) { out.push(text("num", X0 + UX * x, Y0 + 15, t.num(x, 0))); });
      [0, 50, 100, 150, 200].forEach(function (x) { out.push(text("num", X0 - 6, at(0, x)[1] + 4, t.num(x, 0), "end")); });
      out.push(text("lab", 6, 18, vi ? "độ dài trung bình, mắt" : "mean length, units", "start"));
      out.push(text("lab", X0 + UX * 50, Y0 + 33, vi ? "độ chuyển hoá, %" : "conversion, percent"));
      for (p = 0; p <= 99.5; p += p < 90 ? 2 : 0.25) pts.push(at(p, 100 / (100 - p)));
      out.push('<polyline fill="none" stroke-width="2" points="' + pts.map(function (z) { return f1(z[0]) + "," + f1(z[1]); }).join(" ") + '" ' + ink("stroke", TEAL) + "/>");
      q = at(v.done, m.mean);
      out.push('<circle cx="' + f1(q[0]) + '" cy="' + f1(q[1]) + '" r="4.5" ' + ink("fill", BLUE) + "/>");
      out.push(text("lab", GX - 5, 18, vi ? "200 mắt, mạch dài nhất đứng đầu" : "200 units, the longest chain first", "start"));
      chains(N - m.left).forEach(function (n, which) {
        var hex = n === 1 ? GREY : which % 2 ? TEAL : BLUE, line = [];
        for (var u = 0; u < n; u++, k++) {
          r = cell(k);
          line.push(f1(r[0]) + "," + f1(r[1]));
          bonds.push('<rect x="' + f1(r[0] - 3.3) + '" y="' + f1(r[1] - 3.3) + '" width="6.6" height="6.6" ' + ink("fill", hex) + "/>");
        }
        if (n > 1) out.push('<polyline fill="none" stroke-width="1.6" points="' + line.join(" ") + '" ' + ink("stroke", hex) + "/>");
      });
      return out.join("") + bonds.join("");
    },
  };
})());
