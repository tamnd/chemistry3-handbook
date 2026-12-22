/* P2, chapter 4: the number of ways of each split of N particles between two halves of a box. The bars are the counts
   relative to the largest one. With more than 120 particles the bars are finer than the lines of a screen, and one
   shape stands for them. With more than 20 particles, a faint curve shows the peak for 20 on the same axis. */
chbFigure("ways-against-split", (function () {
  var W = 400, H = 216, X0 = 40, X1 = 372, Y0 = 170, Y1 = 48;
  var kept = {};

  function count(n) {                       // ln W for each split, from the ratio of neighbours
    if (kept[n]) return kept[n];
    var ln = [0], k, top, sum = 0, mid = 0, rel;
    for (k = 1; k <= n; k++) ln.push(ln[k - 1] + Math.log((n - k + 1) / k));
    top = ln[n / 2];
    rel = ln.map(function (x) { return Math.exp(x - top); });
    for (k = 0; k <= n; k++) { sum += rel[k]; if (5 * k >= 2 * n && 5 * k <= 3 * n) mid += rel[k]; }
    kept[n] = { rel: rel, ten: top / Math.LN10, middle: 100 * mid / sum };
    return kept[n];
  }
  function X(part) { return X0 + (X1 - X0) * part; }
  function Y(r) { return Y0 - (Y0 - Y1) * r; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function hill(n, t) {                     // the points over the middle of each bar
    return count(n).rel.map(function (r, k) { return t.f2(X(k / n)) + "," + t.f2(Y(r)); }).join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = count(v.n);
      return { n: v.n, away: 50 / Math.sqrt(v.n), middle: c.middle, ten: c.ten, say: v.n <= 8 ? "few" : v.n < 100 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", rel = count(v.n).rel, i, w = (X1 - X0) / v.n, a = Math.min(w * 0.4, 14);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      if (v.n <= 120) {
        rel.forEach(function (r, k) {
          if (r > 0.002) out.push('<rect class="fill-a" fill-opacity="0.75" x="' + t.f2(X(k / v.n) - a) + '" y="' + t.f2(Y(r)) + '" width="' + t.f2(2 * a) + '" height="' + t.f2(Y0 - Y(r)) + '"/>');
        });
      } else {
        out.push('<polygon class="fill-a" fill-opacity="0.75" points="' + X0 + "," + Y0 + " " + hill(v.n, t) + " " + X1 + "," + Y0 + '"/>');
      }
      if (v.n > 20) out.push('<polyline class="ref" fill="none" points="' + hill(20, t) + '"/>', text("num", X(0.7), Y(0.36), vi ? "20 hạt" : "20 particles", "start"));
      out.push('<line class="axis" x1="' + (X0 - 14) + '" y1="' + Y0 + '" x2="' + (X1 + 14) + '" y2="' + Y0 + '"/>');
      [0, 0.25, 0.5, 0.75, 1].forEach(function (p) {
        out.push('<line class="tick" x1="' + X(p) + '" y1="' + Y0 + '" x2="' + X(p) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(p), Y0 + 16, p * v.n));
      });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "số hạt ở nửa bên trái" : "particles in the left half"));

      // the largest number of ways, in full up to a million and as a power of ten above
      var p10 = Math.floor(m.ten + 1e-9), lead = Math.pow(10, m.ten - p10), s;
      s = m.ten < 6 ? String(Math.round(Math.pow(10, m.ten))) + (vi ? " cách" : " ways")
        : t.num(lead, 1) + ' × 10<tspan dy="-4" font-size="8">' + p10 + '</tspan><tspan dx="4" dy="4">' + (vi ? "cách" : "ways") + "</tspan>";
      out.push(text("lab", X(0.5), Y1 - 22, (vi ? "chia đều: " : "even split: ") + s));
      out.push(text("num", X0 - 6, Y1 - 6, vi ? "tất cả bên phải: 1 cách" : "none on the left: 1 way", "start"));
      out.push(text("num", X1 + 6, Y1 - 6, vi ? "tất cả bên trái: 1 cách" : "all on the left: 1 way", "end"));
      return out.join("");
    },
  };
})());
