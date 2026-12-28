/* I2, chapter 7: two of six neighbours go away, and the shelves of the d electrons come apart. See figure.yaml. */
chbFigure("stretch-the-octahedron", (function () {
  var W = 480, H = 350, T = 2.542, ZERO = 212, UNIT = 92, AIMS = "#7C3AED", BETWEEN = "#0F766E", INK = "var(--ink, #1a1a1a)", LIGAND = "#C2410C";
  // name, share of the two and of the four in the fifth power and in the third power of one over the distance
  var LEVEL = [["xz", -8 / 35, -6 / 35, 2 / 7, -2 / 7], ["yz", -8 / 35, -6 / 35, 2 / 7, -2 / 7], ["xy", 2 / 35, -16 / 35, -4 / 7, 4 / 7],
    ["z²", 12 / 35, 9 / 35, 4 / 7, -4 / 7], ["x²−y²", 2 / 35, 19 / 35, -4 / 7, 4 / 7]];
  // One electron into each of the five places, then the others from the lowest place up.
  function held(h, n) {
    var order = [0, 1, 2, 3, 4].sort(function (a, b) { return h[a] - h[b] || a - b; }), out = [1, 1, 1, 1, 1];
    order.slice(0, n - 5).forEach(function (k) { out[k] = 2; });
    return out;
  }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function heights(percent) {
    var a = 1 + percent / 100, b = 1 - percent / 200;
    return LEVEL.map(function (q) { return q[1] * Math.pow(a, -5) + q[2] * Math.pow(b, -5) + T * (q[3] * Math.pow(a, -3) + q[4] * Math.pow(b, -3)); });
  }
  function sum(percent, n) { var h = heights(percent), c = held(h, n); return h.reduce(function (s, e, k) { return s + e * c[k]; }, 0); }
  function round(x) { return Math.round(100 * x) / 100 + 0; }
  function arrow(x, y, up) {
    var s = up ? 4 : -4, a = up ? y - 10 : y + 10;
    return '<path d="M' + x + " " + (up ? y + 9 : y - 9).toFixed(1) + "V" + a.toFixed(1) + "M" + (x - 3) + " " + (a + s).toFixed(1) + "L" + x + " " + a.toFixed(1) + "L" + (x + 3) + " " + (a + s).toFixed(1) + '" style="fill:none;stroke:' + INK + ';stroke-width:1.5"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = heights(v.stretch), gain = round(sum(0, v.n) - sum(v.stretch, v.n));
      return { apart: round(h[4] - h[3]), gain: Math.max(gain, 0), say: v.stretch === 0 ? "equal" : v.n === 9 ? "wins" : v.n === 8 && h[3] < h[2] ? "crossed" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], h = heights(v.stretch), seats = held(h, v.n), cx = 92, cy = 172;
      var far = 78 * (1 + v.stretch / 100 * 3), near = 1 - v.stretch / 200 * 3;                        // the change is drawn three times too large
      var RING = [[-34, -21, 0], [54, -14, 0], [-54, 14, 1], [34, 21, 1]];
      function ball(x, y, r) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="fill:#F1D3C5;stroke:' + LIGAND + ';stroke-width:1.5"/>'; }
      function stick(x, y, w) { return '<line x1="' + cx + '" y1="' + cy + '" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke:' + INK + ";stroke-width:" + w + '"/>'; }
      [0, 1].forEach(function (front) {
        if (front) [-1, 1].forEach(function (s) { out.push(stick(cx, cy + s * far, 2.4), ball(cx, cy + s * far, 11)); });
        RING.forEach(function (p) {
          if (p[2] !== front) return;
          var x = cx + p[0] * near * 1.15, y = cy + p[1] * near * 1.15;
          out.push(stick(x, y, front ? 3 : 1.6), ball(x, y, front ? 12 : 9));
        });
        if (!front) out.push("");
      });
      out.push('<circle cx="' + cx + '" cy="' + cy + '" r="13" style="fill:#CBD5E1;stroke:' + INK + ';stroke-width:1.5"/>');
      out.push(word(cx, 24, vi ? "hai láng giềng lùi ra" : "two go away", "middle"), word(cx, 330, vi ? "bốn láng giềng lại gần" : "four come near", "middle"));
      out.push('<path d="M196 ' + ZERO + "H" + (W - 10) + '" style="stroke:#8A94A3;stroke-width:1;stroke-dasharray:4 3"/>');
      LEVEL.forEach(function (q, k) {
        var x = 224 + 53 * k, y = ZERO - UNIT * h[k], hue = k > 2 ? AIMS : BETWEEN, c = seats[k];
        out.push('<path d="M' + (x - 21) + " " + y.toFixed(1) + "H" + (x + 21) + '" style="stroke:' + hue + ';stroke-width:3.5"/>');
        out.push(arrow(c > 1 ? x - 6 : x, y - 14, true), c > 1 ? arrow(x + 6, y - 14, false) : "", '<rect class="bg" x="' + (x - 21) + '" y="' + (y + 4).toFixed(1) + '" width="42" height="17"/>', word(x, y + 17, q[0], "middle", lit(hue)));
      });
      out.push(word(330, 330, vi ? "độ cao so với trung bình của năm chỗ" : "height about the mean of the five", "middle"));
      return out.join("");
    },
  };
})());
