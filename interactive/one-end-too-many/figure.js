/* M1, chapter 4: the mean length when one sort of ends is there too much. The still twin is figs/M1/m1-04-price-of-a-slip.py. */
chbFigure("one-end-too-many", (function () {
  var W = 440, H = 290, X0 = 62, Y0 = 240, UX = 80, UY = 50;
  var BLUE = "#1D4ED8", GREY = "#6B7280", BROWN = "#C2410C";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function mean(s, free) { return (1 + s) / (1 - s + 2 * s * free); }
  function at(free, x) { return [X0 - UX * lg(free), Y0 - UY * lg(x)]; }
  function curve(s, hex, width) {
    var pts = [], k, q;
    for (k = 0; k <= 160; k++) {
      q = at(Math.pow(10, -k / 40), mean(s, Math.pow(10, -k / 40)));
      pts.push(f1(q[0]) + "," + f1(q[1]));
    }
    return '<polyline fill="none" stroke-width="' + width + '" points="' + pts.join(" ") + '" ' + ink("stroke", hex) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var free = Math.pow(0.5, v.halves), slip = 1 - v.s, share = 100 * slip / (slip + 2 * v.s * free);
      return { free: 100 * free, mean: mean(v.s, free), share: share, say: slip < 1e-9 ? "equal" : share < 50 ? "wait" : "slip" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = at(m.free / 100, m.mean), top, y;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + UX * 4 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="32"/>');
      [[100, 0], [10, 0], [1, 0], [0.1, 1], [0.01, 2]].forEach(function (x, k) { out.push(text("num", X0 + UX * k, Y0 + 15, t.num(x[0], x[1]))); });
      [1, 10, 100, 1000, 10000].forEach(function (x, k) { out.push(text("num", X0 - 6, Y0 - UY * k + 4, k < 4 ? t.num(x, 0) : vi ? "10\u202f000" : "10,000", "end")); });
      out.push(text("lab", 6, 18, vi ? "độ dài trung bình, mắt" : "mean length, units", "start"));
      out.push(text("lab", X0 + UX * 2, Y0 + 33, vi ? "đầu thiếu còn tự do, %" : "free ends of the scarce sort, percent"));
      out.push(curve(1, GREY, v.s < 0.9995 ? 1.5 : 3.5));
      if (v.s < 0.9995) {
        top = (1 + v.s) / (1 - v.s);
        y = at(1, top)[1];
        out.push('<line stroke-width="1" stroke-dasharray="4 3" x1="' + X0 + '" y1="' + f1(y) + '" x2="' + (X0 + UX * 4) + '" y2="' + f1(y) + '" ' + ink("stroke", BROWN) + "/>");
        out.push(text("lab", X0 + 8, y - 6, (vi ? "trần: " : "ceiling: ") + t.num(top, 0), "start", BROWN));
        out.push(curve(v.s, BLUE, 2.2));
      }
      out.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="4.5" ' + ink("fill", BLUE) + "/>");
      return out.join("");
    },
  };
})());
