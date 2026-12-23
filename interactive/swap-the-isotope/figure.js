/* Q1, chapter 4: one valley, six pairs of nuclei. VALLEY is the energy in kJ/mol above the lowest point at 44, 46, ... pm, and LEVEL holds the lowest levels. Both are
   computed by figs/Q1/_q1_04h2.py. The pair of 1 (H), 2 (D) and 3 (T) is the key, the lighter one first. */
chbFigure("swap-the-isotope", (function () {
  var W = 420, H = 262, X0 = 40, X1 = 262, Y0 = 222, R0 = 50, R1 = 136, TOP = 130, DEEP = 458.086, TEAL = "#0F6868";
  var VALLEY = [146.40, 114.60, 88.09, 66.17, 48.25, 33.84, 22.48, 13.82, 7.50, 3.26, 0.83, 0, 0.58, 2.38, 5.26, 9.09, 13.75, 19.13, 25.14, 31.69, 38.71, 46.13, 53.89, 61.95,
    70.24, 78.73, 87.38, 96.14, 105.00, 113.92, 122.88, 131.85, 140.81];             // from 52 pm in steps of 2 pm
  var LEVEL = { 11: [26.084, 75.889, 122.876], 12: [22.623, 66.092, 107.436], 13: [21.344, 62.450, 101.663], 22: [18.505, 54.326, 88.722, 121.717], 23: [16.909, 49.734, 81.367, 111.829],
    33: [15.141, 44.629, 73.159, 100.747, 127.405] };
  var NAME = ["", "H", "D", "T"], BALL = ["", "#F6F7F9", "#C7D8F0", "#8FB3E3"];

  function key(v) { return 10 * Math.min(v.a, v.b) + Math.max(v.a, v.b); }
  function X(r) { return X0 + (X1 - X0) * (r - R0) / (R1 - R0); }
  function Y(e) { return Y0 - (Y0 - 34) * e / TOP; }
  function wall(e, side) {                        // where the valley has the energy e, left (-1) or right (1)
    var k = 11, a, b;
    while (VALLEY[k + side] < e) k += side;
    a = VALLEY[k]; b = VALLEY[k + side];
    return 52 + 2 * (k + side * (e - a) / (b - a));
  }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = key(v), e = LEVEL[k];
      return { rest: e[0], need: DEEP - e[0], gap: e[1] - e[0], say: { 11: "hh", 22: "dd", 33: "tt" }[k] || "mixed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], at = [], k, y = Y(m.rest), A = 330;
      for (k = 0; k <= 120; k += 20) out.push('<path class="tick" d="M' + X0 + " " + t.f2(Y(k)) + 'h-4"/>', text("num", X0 - 7, Y(k) + 3.5, String(k), "end"));
      for (k = 60; k <= 120; k += 20) out.push('<path class="tick" d="M' + t.f2(X(k)) + " " + Y0 + 'v4"/>', text("num", X(k), Y0 + 15, String(k)));
      out.push('<path class="axis" d="M' + X0 + " 28V" + Y0 + "H" + X1 + '"/>', text("lab", 8, 17, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start"));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "khoảng cách giữa hai hạt nhân, pm" : "distance of the two nuclei, pm"));
      LEVEL[11].forEach(function (e) { out.push('<path class="ref" d="M' + t.f2(X(wall(e, -1))) + " " + t.f2(Y(e)) + "H" + t.f2(X(wall(e, 1))) + '"/>'); });
      at.push(t.f2(X(wall(TOP, -1))) + " " + t.f2(Y(TOP)));
      VALLEY.forEach(function (e, i) { if (e < TOP) at.push(t.f2(X(52 + 2 * i)) + " " + t.f2(Y(e))); });
      at.push(t.f2(X(wall(TOP, 1))) + " " + t.f2(Y(TOP)));
      out.push('<path fill="none" stroke="' + TEAL + '" stroke-width="2.2" stroke-linejoin="round" d="M' + at.join("L") + '"/>');
      LEVEL[key(v)].forEach(function (e, i) {
        out.push('<path class="line" style="stroke-width:' + (i ? 1.3 : 2.8) + '" d="M' + t.f2(X(wall(e, -1))) + " " + t.f2(Y(e)) + "H" + t.f2(X(wall(e, 1))) + '"/>');
      });
      // the way out: from the lowest level to two free atoms, far above the picture
      out.push('<path class="ref" d="M' + t.f2(X(wall(m.rest, 1))) + " " + t.f2(y) + "H" + A + '"/>');
      out.push('<path class="line" d="M' + A + " " + t.f2(y) + "V40M" + (A - 5) + " 46L" + A + " 38L" + (A + 5) + ' 46M290 36H410"/>');
      out.push('<path class="bg" d="M' + (A - 9) + " 78l18 -8v10l-18 8Z" + '"/><path class="line" d="M' + (A - 9) + " 78l18 -8M" + (A - 9) + ' 88l18 -8"/>');
      out.push(text("lab", 350, 26, vi ? "hai nguyên tử tự do" : "two free atoms"), text("lab", A + 10, 125, t.num(m.need, 1), "start"), text("lab", A + 10, 139, "kJ/mol", "start"));
      [[v.a, A - 16], [v.b, A + 16]].forEach(function (n) {
        out.push('<circle class="atom" cx="' + n[1] + '" cy="234" r="15" fill="' + BALL[n[0]] + '"/><text class="symbol" x="' + n[1] + '" y="238.5" font-size="13" fill="#1F2328" text-anchor="middle">' + NAME[n[0]] + "</text>");
      });
      out.push(text("lab", X(118), Y(6), vi ? "nét đứt: H–H" : "dashed: H–H"));
      return out.join("");
    },
  };
})());
