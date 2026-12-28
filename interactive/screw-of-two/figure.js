/* M2, chapter 2: a 2_1 axis. The reader turns a pale copy of the crystal about the axis and pushes it up, until each body lies on another one.
   Ideal bodies, lengths in pm. The still twin is figs/M2/m2-02-cells.py (m2-02-screw-of-two). */
chbFigure("screw-of-two", (function () {
  var S = chbSpace, W = 440, H = 290, D = Math.PI / 180, EDGE = 520, OUT = 180, WAY = [40, 90, 95], o = { turn: 0, tilt: 12, cx: 130, cy: 246, scale: 0.172 };
  // body number n of the crystal, turned by w degrees about the axis and pushed up by h pm: the middle of the ball and the end of its pointer
  function body(n, w, h) {
    var a = (180 * n + 20 + w) * D, up = EDGE * n / 2 + h;
    function round(x, z) { return [x * Math.cos(a) + z * Math.sin(a), z * Math.cos(a) - x * Math.sin(a)]; }
    var p = round(OUT, 0), q = round(OUT + WAY[0], WAY[2]);
    return [[p[0], up, p[1]], [q[0], up + WAY[1], q[1]]];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = EDGE * v.push / 100, one = body(0, v.half, h)[0], gap = 1e9;
      for (var n = -2; n <= 3; n++) {
        var p = body(n, 0, 0)[0];
        gap = Math.min(gap, Math.hypot(p[0] - one[0], p[1] - one[1], p[2] - one[2]));
      }
      return { gap: gap, say: v.half === 0 && v.push === 0 ? "start" : gap < 0.01 ? "fits" : v.half === 180 && v.push === 0 ? "turned" : v.half === 0 && v.push === 50 ? "pushed" : "between" };
    },
    draw: function (v, m, t) {
      var all = [], vi = t.lang === "vi", n;
      function show(b, big, small, look) {
        var p = S.place(b[0], o, true), q = S.place(b[1], o, true), r = 40 * o.scale;
        all.push({ z: (p.z + q.z) / 2, svg: "<g " + look + '><line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + small + '" stroke-width="4"/></g>' });
        all.push({ z: p.z + 40, svg: "<g " + look + '><circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(1.6 * r) + '" fill="' + big + '" stroke="currentColor" stroke-width="0.9"/></g>' });
        all.push({ z: q.z + 22, svg: "<g " + look + '><circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(0.95 * r) + '" fill="' + small + '" stroke="currentColor" stroke-width="0.9"/></g>' });
      }
      for (n = 0; n < 5; n++) show(body(n, 0, 0), "#0F6868", "#C77700", "");
      if (m.say !== "start") for (n = 0; n < 4; n++) show(body(n, v.half, EDGE * v.push / 100), "#BE123C", "#F9A8B8", 'opacity="0.62"');
      for (n = -4; n < 46; n++) {
        var a = S.place([0, 30 * n, 0], o, true), b = S.place([0, 30 * (n + 1), 0], o, true);
        all.push({ z: 0, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="#1D4ED8" stroke-width="1.8"/>' });
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var words = vi ? ["xanh: tinh thể", "đỏ: bản sao", "", "xoay " + v.half + "°", "đẩy lên " + t.num(v.push / 100, 2) + " b"] : ["green: the crystal", "red: the copy", "", "turned by " + v.half + "°", "pushed up by " + t.num(v.push / 100, 2) + " b"];
      words.forEach(function (w, i) { if (w) out += '<text class="lab" x="276" y="' + (100 + 23 * i) + '">' + w + "</text>"; });
      return out;
    },
  };
})());
