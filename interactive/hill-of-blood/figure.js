/* B1, chapter 6: four Hill numbers with the half pressure of blood, 3.55 kPa. The still picture is figs/B1/b1-06-slide-hill.py. See figure.yaml. */
chbFigure("hill-of-blood", (function () {
  var W = 440, H = 270, X0 = 46, Y0 = 226, PX = 22, PY = 190, HALF = 3.55, LUNG = 13.3, WORK = 2.7, RED = "#BE123C", GREEN = "#0F766E";
  function y(p, n) { return p > 0 ? Math.pow(p, n) / (Math.pow(p, n) + Math.pow(HALF, n)) : 0; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var up = 100 * y(LUNG, v.n), down = 100 * y(WORK, v.n);
      return { up: up, down: down, gives: up - down, say: v.n === 1 ? "one" : v.n === 4 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function at(p, s) { return [X0 + PX * p, Y0 - PY * s]; }
      function text(x, yy, s, anchor, colour) { return '<text class="lab" x="' + f2(x) + '" y="' + f2(yy) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
      function line(a, b, cls, more) { return '<line class="' + cls + '" x1="' + f2(a[0]) + '" y1="' + f2(a[1]) + '" x2="' + f2(b[0]) + '" y2="' + f2(b[1]) + '"' + (more || "") + "/>"; }
      function path(n, colour, width) {
        var d = "";
        for (var k = 0; k <= 140; k++) { var q = at(k / 10, y(k / 10, n)); d += (k ? "L" : "M") + f2(q[0]) + " " + f2(q[1]); }
        return '<path fill="none" stroke="' + colour + '" stroke-width="' + width + '" d="' + d + '"/>';
      }
      [0.5, 1].forEach(function (s) { out += line(at(0, s), at(14, s), "grid") + text(X0 - 8, at(0, s)[1] + 4, t.num(s, s < 1 ? 1 : 0), "end"); });
      out += line(at(0, 0), at(14.4, 0), "axis") + line(at(0, 0), at(0, 1.06), "axis") + text(X0 - 8, Y0 + 4, "0", "end");
      [0, 5, 10].forEach(function (p) { out += line(at(p, 0), [at(p, 0)[0], Y0 + 4], "axis") + text(at(p, 0)[0], Y0 + 17, String(p), "middle"); });
      out += text(at(7, 0)[0], Y0 + 36, vi ? "áp suất, kPa" : "pressure, kPa", "middle");
      if (v.n !== 1) out += path(1, "#9AA1AB", 1.2);
      [[WORK, m.down, vi ? "cơ" : "muscle"], [LUNG, m.up, vi ? "phổi" : "lung"]].forEach(function (e) {
        var q = at(e[0], e[1] / 100);
        out += line(at(e[0], 0), at(e[0], 1), "grid") + line(q, at(15, e[1] / 100), "grid") + text(at(e[0], 1)[0], at(0, 1)[1] - 8, e[2], "middle");
      });
      out += path(v.n, RED, 2.6);
      [[WORK, m.down], [LUNG, m.up], [HALF, 50]].forEach(function (e, k) { var q = at(e[0], e[1] / 100); out += '<circle cx="' + f2(q[0]) + '" cy="' + f2(q[1]) + '" r="' + (k < 2 ? 4.5 : 3) + '" fill="' + (k < 2 ? RED : "#6B7280") + '"/>'; });
      var a = at(15, m.up / 100), b = at(15, m.down / 100);
      out += '<path fill="none" stroke="' + GREEN + '" stroke-width="2" d="M' + f2(a[0]) + " " + f2(a[1]) + "L" + f2(b[0]) + " " + f2(b[1]) + "M" + f2(b[0] - 5) + " " + f2(b[1] - 8) + "L" + f2(b[0]) + " " + f2(b[1]) + "L" + f2(b[0] + 5) + " " + f2(b[1] - 8) + '"/>';
      return out + text(a[0] + 9, (a[1] + b[1]) / 2 + 4, t.num(m.gives, 0), "start", GREEN);
    },
  };
})());
