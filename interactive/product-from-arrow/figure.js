/* O1, chapter 4: two arrows, read as two orders. The upper row has the step with its arrows, and the lower row is the copy that the reader changes. */
chbFigure("product-from-arrow", (function () {
  var W = 420, H = 252, B = 34, FROM = "#1D4ED8", OUT = "#B45309";
  var INK = { H: "", N: "#0353C9", C: "", Cl: "#34794E" };
  // Atoms in bond lengths from nitrogen, with y up, and the pairs of dots by the direction in degrees.
  var ATOMS = [["N", 0, 0], ["H", -0.5, 0.87], ["H", -1, 0], ["H", -0.5, -0.87], ["C", 2.3, 0], ["H", 2.3, 1], ["H", 2.3, -1], ["H", 1.75, 0.8], ["Cl", 3.45, 0]];
  function world(k) {
    var lines = [[0, 1], [0, 2], [0, 3], [4, 5], [4, 6], [4, 7]], pairs = [[8, 0], [8, 90], [8, 270]];
    if (k < 2) lines.push([4, 8]); else pairs.push([8, 180]);
    if (k < 3) pairs.push([0, 0]); else lines.push([0, 4]);
    return { lines: lines, pairs: pairs };
  }
  function at(w, i) { return w.lines.filter(function (l) { return l[0] === i || l[1] === i; }).length; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = world(v.step);
      return { atc: at(w, 4), atn: at(w, 0), all: 2 * (w.lines.length + w.pairs.length), say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size, fill, anchor) {
        out.push('<text class="lab" style="stroke:none;font-size:' + size + "px" + (fill ? ";fill:" + fill : "") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>");
      }
      function molecules(w, x0, y0, signs) {
        // The chloride ion moves a little to the right when its line has gone, and the group of carbon comes nearer when the new line is drawn.
        var joined = w.lines.some(function (l) { return l[0] === 0 && l[1] === 4; }), free = !w.lines.some(function (l) { return l[1] === 8; });
        var p = ATOMS.map(function (a, i) {
          return [x0 + B * (a[1] + (joined && i > 3 && i < 8 ? -1.15 : 0) + (free && i === 8 ? 0.35 : 0)), y0 - B * a[2]];
        });
        w.lines.forEach(function (l) {
          var a = p[l[0]], b = p[l[1]], d = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / d, (b[1] - a[1]) / d], g = l[1] === 8 ? 12 : 8.5;
          var fresh = l[0] === 0 && l[1] === 4;
          out.push('<line class="line"' + (fresh ? ' style="stroke:' + FROM + ';stroke-width:2.4"' : "") + ' x1="' + t.f2(a[0] + 8.5 * u[0]) + '" y1="' + t.f2(a[1] + 8.5 * u[1]) + '" x2="' + t.f2(b[0] - g * u[0]) + '" y2="' + t.f2(b[1] - g * u[1]) + '"/>');
        });
        ATOMS.forEach(function (a, i) { text(p[i][0], p[i][1] + 5, a[0], 14, INK[a[0]]); });
        w.pairs.forEach(function (q) {
          var a = q[1] * Math.PI / 180, u = [Math.cos(a), -Math.sin(a)], r = q[0] === 8 && q[1] % 180 === 0 ? 13 : 11, fill = q[0] === 8 && q[1] === 180 ? OUT : "";
          [-3, 3].forEach(function (s) {
            out.push('<circle class="dot"' + (fill ? ' style="fill:' + fill + '"' : "") + ' cx="' + t.f2(p[q[0]][0] + r * u[0] - s * u[1]) + '" cy="' + t.f2(p[q[0]][1] + r * u[1] + s * u[0]) + '" r="1.8"/>');
          });
        });
        if (signs) { text(p[0][0] + 11, p[0][1] - 7, "+", 14, INK.N); text(p[8][0] + 14, p[8][1] - 8, "−", 14, INK.Cl); }
        return p;
      }
      function curve(a, c, b, colour, n, x, y) {
        var d = Math.hypot(b[0] - c[0], b[1] - c[1]), u = [(b[0] - c[0]) / d, (b[1] - c[1]) / d];
        out.push('<path fill="none" stroke="' + colour + '" stroke-width="1.7" d="M' + a.join(" ") + "Q" + c.join(" ") + " " + (b[0] - 5 * u[0]).toFixed(1) + " " + (b[1] - 5 * u[1]).toFixed(1) + '"/>');
        out.push('<path fill="' + colour + '" d="M' + b[0] + " " + b[1] + "L" + [[1, 1], [1, -1]].map(function (s) {
          return (b[0] - 8 * u[0] - 3.4 * s[1] * u[1]).toFixed(1) + " " + (b[1] - 8 * u[1] + 3.4 * s[1] * u[0]).toFixed(1);
        }).join("L") + 'Z"/>');
        text(x, y, n, 12, colour);
      }
      var x0 = 50, y0 = 58, p = molecules(world(1), x0, y0, false), done = v.step;
      curve([x0 + 13, y0 - 5], [x0 + 38, y0 - 34], [p[4][0] - 11, y0 - 6], FROM, "1", x0 + 36, y0 - 26);
      curve([(p[4][0] + p[8][0]) / 2, y0 - 3], [p[8][0] - 10, y0 - 34], [p[8][0] + 1, y0 - 16], OUT, "2", p[8][0] - 12, y0 - 31);
      [[FROM, "1", vi ? ["Lấy hai chấm của N,", "vẽ một gạch nối từ N đến C."] : ["Take the two dots of N,", "and draw a line from N to C."], 3],
        [OUT, "2", vi ? ["Xoá gạch nối giữa C và Cl,", "vẽ hai chấm ở Cl."] : ["Take the line from C to Cl,", "and draw two dots at Cl."], 2]].forEach(function (o, i) {
        var y = 10 + 50 * i, lit = done >= o[3];
        out.push('<rect x="220" y="' + y + '" width="192" height="42" rx="5" fill="' + o[0] + '" fill-opacity="' + (lit ? 0.2 : 0.05) + '" stroke="' + o[0] + '"/>');
        text(233, y + 26, o[1], 14, o[0]);
        text(248, y + 18, o[2][0], 11.5, "", "start"); text(248, y + 33, o[2][1], 11.5, "", "start");
      });
      out.push('<line class="grid" x1="8" y1="122" x2="412" y2="122"/>');
      text(10, 142, vi ? "Bản chép của bạn" : "Your copy", 12, "", "start");
      molecules(world(v.step), 150, 192, v.step === 4);
      return out.join("");
    },
  };
})());
