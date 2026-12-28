/* I3, chapter 5: an ethyl group leaves a metal as ethene, in four steps. See figure.yaml. */
chbFigure("way-out-in-four-frames", (function () {
  var W = 440, H = 320, BROWN = "#B45309", GREY = "#64748B", RED = "#BE123C", TEAL = "#0E7490", M = [150, 225];
  // places of the two carbon atoms and of the hydrogen atom that moves, then the four others as [on which carbon, right, up]
  var STEP = {
    1: { a: [150, 135], b: [225, 90], h: [262, 116], rest: [[0, -34, 8], [0, -16, 32], [1, 4, 36], [1, 34, 16]] },
    2: { a: [150, 135], b: [236, 118], h: [232, 172], rest: [[0, -34, 8], [0, -16, 32], [1, 10, 34], [1, 36, 6]] },
    3: { a: [112, 128], b: [188, 128], h: [236, 225], rest: [[0, -34, 12], [0, -26, -24], [1, 34, 12], [1, 26, -24]] },
    4: { a: [262, 62], b: [338, 62], h: [236, 225], rest: [[0, -26, 24], [0, -26, -24], [1, 26, 24], [1, 26, -24]] },
  };
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { count: v.step === 1 || v.step === 4 ? 16 : 18, places: v.step === 1 || v.step === 4 ? 1 : 0, say: ["wait", "lean", "over", "gone"][v.step - 1] };
    },
    draw: function (v, m, t) {
      var p = STEP[v.step], vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function stick(a, b, c, dash, n) {
        var d = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = -(b[1] - a[1]) / d, uy = (b[0] - a[0]) / d, k, s;
        for (k = 0; k < (n || 1); k += 1) {
          s = 8 * (k - ((n || 1) - 1) / 2);
          out.push('<line x1="' + t.f2(a[0] + s * ux) + '" y1="' + t.f2(a[1] + s * uy) + '" x2="' + t.f2(b[0] + s * ux) + '" y2="' + t.f2(b[1] + s * uy) + '" style="stroke:' + c + ";stroke-width:4" +
            (dash ? ";stroke-dasharray:6 5" : "") + '"/>');
        }
      }
      function ball(q, r, fill, edge, s, ink) {
        out.push('<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + r + '" style="fill:' + fill + ";stroke:" + edge + ';stroke-width:2"/><text x="' + q[0] + '" y="' + (q[1] + 5) +
          '" text-anchor="middle" style="font-size:15px;fill:' + ink + '">' + s + "</text>");
      }
      function empty(x, y) {
        out.push('<rect x="' + (x - 19) + '" y="' + (y - 19) + '" width="38" height="38" style="fill:none;stroke:' + TEAL + ';stroke-width:2.5;stroke-dasharray:6 5"/><text class="lab" x="' + x + '" y="' +
          (y + 38) + '" text-anchor="middle" style="fill:' + TEAL + '">' + (vi ? "trống" : "empty") + "</text>");
      }
      if (v.step < 3) stick(M, p.a, GREY);
      if (v.step === 2) stick(M, p.h, RED, true);
      if (v.step < 3) stick(p.b, p.h, GREY); else stick(M, p.h, GREY);
      if (v.step === 3) stick(M, [150, 128], RED, true);
      stick(p.a, p.b, GREY, false, v.step > 2 ? 2 : 1);
      p.rest.forEach(function (q) { var c = q[0] ? p.b : p.a; stick(c, [c[0] + q[1], c[1] - q[2]], GREY); });
      p.rest.forEach(function (q) { var c = q[0] ? p.b : p.a; ball([c[0] + q[1], c[1] - q[2]], 11, "#FFFFFF", BROWN, "H", "#1F2328"); });
      if (v.step === 1) empty(236, 225);
      if (v.step === 4) empty(150, 128);
      ball(M, 28, "#CBD5E1", "#334155", "M", "#1F2328");
      ball(p.a, 16, "#C3CBD5", GREY, "C", "#1F2328");
      ball(p.b, 16, "#C3CBD5", GREY, "C", "#1F2328");
      ball(p.h, 13, BROWN, BROWN, "H", "#FFFFFF");
      out.push('<text class="lab" x="150" y="298" text-anchor="middle" style="font-weight:700">' + (vi ? "số đếm " : "count ") + m.count + "</text>");
      return out.join("");
    },
  };
})());
