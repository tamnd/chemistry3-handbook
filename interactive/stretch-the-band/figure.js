/* M1, chapter 13: a net of ties and strands at a length that the reader chooses. The still twin is figs/M1/m1-13-stretch-a-net.py. */
chbFigure("stretch-the-band", (function () {
  var W = 440, H = 270, N = 4, STEP = 42, LONG = 2.9 * STEP, CX = 220, CY = 118, BLUE = "#1D4ED8", ORANGE = "#B45309", RED = "#BE123C", DOTS = 48;
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s) { return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="middle">' + s + "</text>"; }
  function tie(i, j, s) { return [CX + (i - (N - 1) / 2) * STEP * s, CY + (j - (N - 1) / 2) * STEP / Math.sqrt(s)]; }
  function strand(p, q, k) {                                 // a bent line from p to q; its height is found so that the length stays LONG
    var d = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / d, (q[1] - p[1]) / d], sign = k % 2 ? 1 : -1, low = 0, high = LONG, a, n, t, line, sum, z;
    function make(a) {
      line = [];
      for (n = 0; n <= DOTS; n++) {
        t = Math.PI * n / DOTS;
        z = sign * a * (Math.sin((4 + k % 3) * t) + 0.35 * Math.sin((2 + k % 2) * t));
        line.push([p[0] + u[0] * d * n / DOTS - u[1] * z, p[1] + u[1] * d * n / DOTS + u[0] * z]);
      }
      sum = 0;
      for (n = 1; n <= DOTS; n++) sum += Math.hypot(line[n][0] - line[n - 1][0], line[n][1] - line[n - 1][1]);
      return sum;
    }
    for (var r = 0; r < 24; r++) {
      a = (low + high) / 2;
      if (make(a) < LONG) low = a; else high = a;
    }
    return '<polyline fill="none" stroke-width="1.5" points="' + line.map(function (w) { return f1(w[0]) + "," + f1(w[1]); }).join(" ") + '" ' + ink("stroke", BLUE) + "/>";
  }
  function arrow(x, y, side) {
    return '<line stroke-width="2.4" x1="' + f1(x) + '" y1="' + y + '" x2="' + f1(x + side * 10) + '" y2="' + y + '" ' + ink("stroke", RED) + "/>" +
      '<polygon points="' + f1(x + side * 18) + "," + y + " " + f1(x + side * 9) + "," + (y - 5) + " " + f1(x + side * 9) + "," + (y + 5) + '" ' + ink("fill", RED) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { thick: 100 / Math.sqrt(v.pull), straight: 100 * v.pull * STEP / LONG, say: v.pull < 1.25 ? "rest" : v.pull < 2.45 ? "open" : "taut" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], ties = [], s = v.pull, i, j, p, k = 0, end = tie(N - 1, 0, s)[0];
      for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
        p = tie(i, j, s);
        if (i < N - 1) out.push(strand(p, tie(i + 1, j, s), k++));
        if (j < N - 1) out.push(strand(p, tie(i, j + 1, s), k++));
        ties.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="4.5" ' + ink("fill", ORANGE) + "/>");
      }
      if (s > 1) out.push(arrow(end + 20, CY, 1), arrow(2 * CX - end - 20, CY, -1));
      out.push(text(CX, H - 12, t.lang === "vi" ? "hình vẽ, không phải dây để kéo" : "a drawing, not a band to pull"));
      return out.join("") + ties.join("");
    },
  };
})());
