/* A3, chapter 2: a weak peak comes out of the noise when scans are added; see figure.yaml. */
chbFigure("add-the-scans", (function () {
  var W = 460, H = 260, X0 = 44, X1 = 440, MID = 160, UNIT = 34, POINTS = 160, MOST = 100, BLUE = "#1D4ED8", GREY = "#6B7280", sums = null;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function noise() {                                                                                       // the sum of the first n scans, from one fixed seed
    var seed = 20261225, n, k, row, last = [];
    function next() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (k = 0; k < POINTS; k += 1) last.push(0);
    sums = [last];
    for (n = 0; n < MOST; n += 1) {
      row = [];
      for (k = 0; k < POINTS; k += 1) row.push(last[k] + Math.sqrt(-2 * Math.log(next())) * Math.cos(2 * Math.PI * next()));
      sums.push(row); last = row;
    }
  }
  function px(k) { return X0 + (X1 - X0) * k / (POINTS - 1); }
  function peak(k) { return Math.exp(-Math.pow(k - 80, 2) / (2 * 49)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ratio = v.height * Math.sqrt(v.scans), need = Math.ceil(Math.pow(10 / v.height, 2) - 1e-9);
      return { noise: 1 / Math.sqrt(v.scans), ratio: ratio, need: need, say: ratio < 3 ? "lost" : ratio < 10 ? "seen" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", hill = "M" + X0 + " " + MID, k, x, u;
      if (!sums) noise();
      for (k = 0; k < POINTS; k += 1) {
        hill += "L" + t.f2(px(k)) + " " + t.f2(MID - UNIT * v.height * peak(k));
        d += (k ? "L" : "M") + t.f2(px(k)) + " " + t.f2(Math.max(30, Math.min(236, MID - UNIT * (v.height * peak(k) + sums[v.scans][k] / v.scans))));
      }
      out += '<path fill-opacity="0.25" ' + ink("fill", GREY) + ' d="' + hill + "L" + X1 + " " + MID + 'Z"/>';
      out += '<line class="axis" x1="' + X0 + '" y1="' + MID + '" x2="' + X1 + '" y2="' + MID + '"/>';
      out += '<path fill="none" stroke-width="1.6" ' + ink("stroke", BLUE) + ' d="' + d + '"/>';
      x = 24; u = UNIT * m.noise;
      out += '<line stroke-width="2.4" ' + ink("stroke", GREY) + ' x1="' + x + '" y1="' + t.f2(MID - u) + '" x2="' + x + '" y2="' + MID + '"/>' + text("num", 16, 253, vi ? "vạch bên trái: nhiễu của một điểm" : "bar at the left: the noise of one point", "start");
      return out + text("num", 16, 18, vi ? "xám: pic thật" : "grey: the true peak", "start") + text("num", X1, 18, vi ? "xanh lam: trung bình của các lượt quét" : "blue: the mean of the scans", "end");
    },
  };
})());
