/* F1, chapter 10: the sum of a tone of 3 Hz with the amplitude 2 and one of 5 Hz with the amplitude 1, seen by a runner. Left the way of
   the tip and its mean, right the length of the mean for each pace. The colours are those of the chapter (figs/F1/_f1_10.py), mixed with
   the ink of the page. */
chbFigure("run-along", (function () {
  var W = 400, H = 224, FIRST = "#2F6690", SECOND = "#B3471B", SUM = "#0F6868", CX = 92, CY = 98, U = 26, X0 = 216, X1 = 388, Y0 = 176, UP = 66;
  var TURN = 2 * Math.PI, TONES = [[3, 2], [5, 1]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (style ? ' style="' + style + '"' : "") + "/>";
  }
  function line(points, hex, width, dash) {
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", hex) + '" points="' + points.join(" ") + '"/>';
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }

  function X(k) { return X0 + (X1 - X0) * k / 8; }
  // the mean of the sum over the record, as two shadows
  function mean(k, time) {
    var re = 0, im = 0;
    TONES.forEach(function (tone) {
      var a = TURN * (tone[0] - k) * time;
      re += tone[1] * (a === 0 ? 1 : Math.sin(a) / a);
      im += tone[1] * (a === 0 ? 0 : (1 - Math.cos(a)) / a);
    });
    return [re, im];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      function whole(nu) { var turns = nu * v.time; return Math.abs(turns - Math.round(turns)) < 1e-9; }
      var m = mean(v.k, v.time), size = Math.sqrt(m[0] * m[0] + m[1] * m[1]);
      return { re: m[0], im: m[1], size: size,
        say: v.k === 3 ? "slow" : v.k === 5 ? "fast" : whole(3 - v.k) && whole(5 - v.k) ? "none" : "rest" };
    },
    draw: function (v, m, t) {
      var out = [], i, s, p, a, b, way = [], curve = [], n = 240 * v.time;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(seg("axis", CX - 86, CY, CX + 86, CY), seg("axis", CX, CY + 86, CX, CY - 86));
      for (i = 0; i <= n; i++) {
        s = v.time * i / n; a = TURN * (3 - v.k) * s; b = TURN * (5 - v.k) * s;
        way.push(t.f2(CX + U * (2 * Math.cos(a) + Math.cos(b))) + "," + t.f2(CY - U * (2 * Math.sin(a) + Math.sin(b))));
      }
      out.push(line(way, v.k === 3 ? FIRST : v.k === 5 ? SECOND : SUM, 1.3));
      a = CX + U * m.re; b = CY - U * m.im;
      out.push('<g stroke-width="2.6">', seg("", a - 6, b - 6, a + 6, b + 6, "stroke:var(--ink, #1a1a1a)"), seg("", a - 6, b + 6, a + 6, b - 6, "stroke:var(--ink, #1a1a1a)"), "</g>");
      out.push(text("num", CX, 206, t.lang === "vi" ? "đường đi của đầu mũi tên" : "way of the tip"));
      [1, 2].forEach(function (y) { out.push(seg("grid", X0, Y0 - UP * y, X1, Y0 - UP * y), text("num", X0 - 5, Y0 - UP * y + 4, y, "end")); });
      for (i = 0; i <= 320; i++) {
        p = mean(i / 40, v.time);
        curve.push(t.f2(X(i / 40)) + "," + t.f2(Y0 - UP * Math.sqrt(p[0] * p[0] + p[1] * p[1])));
      }
      out.push(line(curve, SUM, 1.4), seg("axis", X0, Y0, X1, Y0));
      out.push(seg("ref", X(v.k), Y0, X(v.k), Y0 - UP * m.size), dot(X(v.k), Y0 - UP * m.size, 4, SUM));
      [0, 1, 2, 3, 4, 5, 6, 7, 8].forEach(function (k) { out.push(seg("tick", X(k), Y0, X(k), Y0 + 4), text("num", X(k), Y0 + 16, k)); });
      out.push(text("lab", X1, 206, t.lang === "vi" ? "nhịp chạy (Hz)" : "pace of the runner (Hz)", "end"));
      return out.join("");
    }
  };
})());
