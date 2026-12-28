/* B3, chapter 7: a chain of twelve letters loses an intron of six. A disc is a phosphate that holds two sugars; an arrow is an attack.
   The still twin is figs/B3/b3-07-two-steps-no-loss.py. */
chbFigure("two-steps-no-loss", (function () {
  var W = 440, H = 190, D = 33, Y = 128, HOT = "#BE123C", INK = ["#0F6868", "#A16207", "#1D4ED8"], SAY = ["before", "first", "loop", "second", "done"];
  var NOOSE = { 3: [6.55, 0.95], 4: [5.7, 1.45], 5: [4.75, 1.45], 6: [4.5, 0.55], 7: [5.55, 0.05], 8: [6.75, 0] };
  function pairs(step) {                                     // which sugars a phosphate holds together; the first one gives its 3' or 2' oxygen
    var p = [];
    for (var k = 0; k < 11; k++) p.push([k, k + 1]);
    if (step >= 2) p[2] = [7, 3];
    if (step >= 4) p[8] = [2, 9];
    return p;
  }
  function places(step) {
    var out = [], k;
    for (k = 0; k < 12; k++) out.push([0.7 + k, 0]);
    if (step >= 2) for (k in NOOSE) out[k] = step >= 4 ? [NOOSE[k][0] + 2.7, NOOSE[k][1]] : NOOSE[k];
    if (step === 2 || step === 3) for (k = 9; k < 12; k++) out[k] = [k - 1.25, 0];
    if (step >= 4) for (k = 9; k < 12; k++) out[k] = [k - 5.3, 0];
    return out.map(function (p) { return [p[0] * D, Y - p[1] * D]; });
  }
  function free(p) {                                         // the letters whose 3' oxygen holds no phosphate
    var out = [];
    for (var k = 0; k < 12; k++) if (!p.some(function (q) { return q[0] === k && !(k === 7 && q[1] === 3); })) out.push(k);
    return out;
  }
  function pieces(p) {
    var g = [];
    for (var k = 0; k < 12; k++) g.push(k);
    p.forEach(function (q) { var a = g[q[0]], b = g[q[1]]; g = g.map(function (x) { return x === b ? a : x; }); });
    return g.filter(function (x, i) { return g.indexOf(x) === i; }).length;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pairs(v.step);
      return { discs: p.length, ends: free(p).length, pieces: pieces(p), say: SAY[v.step] };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", q = places(v.step), p = pairs(v.step), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function mid(a, b) { return [(q[a][0] + q[b][0]) / 2, (q[a][1] + q[b][1]) / 2]; }
      p.forEach(function (e) {
        var a = q[e[0]], b = q[e[1]], c = mid(e[0], e[1]), hot = (e[0] === 7 && e[1] === 3) || (e[0] === 2 && e[1] === 9);
        var goal = (v.step === 1 && e[0] === 2) || (v.step === 3 && e[0] === 8);
        out += '<line x1="' + f2(a[0]) + '" y1="' + f2(a[1]) + '" x2="' + f2(b[0]) + '" y2="' + f2(b[1]) + '" stroke="' + (hot ? HOT : "#6B7280") + '" stroke-width="2.5"' + (goal ? ' stroke-dasharray="3 3"' : "") + "/>";
        out += '<circle cx="' + f2(c[0]) + '" cy="' + f2(c[1]) + '" r="' + (goal ? 6.5 : 5) + '" fill="' + (hot ? HOT : "#F3C9B4") + '" stroke="' + (hot || goal ? HOT : "#C2410C") + '" stroke-width="' + (goal ? 2.5 : 1.2) + '"/>';
      });
      q.forEach(function (a, k) {
        var ink = INK[k < 3 ? 0 : k < 9 ? 1 : 2];
        out += '<rect x="' + f2(a[0] - 8.5) + '" y="' + f2(a[1] - 8.5) + '" width="17" height="17" rx="2" fill="' + ink + '"/>';
        if (k === 7) out += '<text x="' + f2(a[0]) + '" y="' + f2(a[1] + 4.5) + '" text-anchor="middle" font-size="13" fill="#FFFFFF">A</text>';
      });
      free(p).forEach(function (k) { if (v.step !== 3 || k !== 2) out += '<text class="lab" x="' + f2(q[k][0] + 12) + '" y="' + f2(q[k][1] + 5) + '">OH</text>'; });
      function attack(a, b, high) {
        var c = [(a[0] + b[0]) / 2, a[1] + high], d = Math.hypot(b[0] - c[0], b[1] - c[1]), u = [(b[0] - c[0]) / d, (b[1] - c[1]) / d], e = [b[0] - 9 * u[0], b[1] - 9 * u[1]], n = [-u[1], u[0]];
        return '<path fill="none" stroke="' + HOT + '" stroke-width="2.2" d="M' + f2(a[0]) + " " + f2(a[1]) + "Q" + f2(c[0]) + " " + f2(c[1]) + " " + f2(e[0] - 6 * u[0]) + " " + f2(e[1] - 6 * u[1]) + '"/><path fill="' + HOT + '" d="M' +
          f2(e[0]) + " " + f2(e[1]) + "L" + f2(e[0] - 9 * u[0] + 4 * n[0]) + " " + f2(e[1] - 9 * u[1] + 4 * n[1]) + "L" + f2(e[0] - 9 * u[0] - 4 * n[0]) + " " + f2(e[1] - 9 * u[1] - 4 * n[1]) + 'Z"/>';
      }
      if (v.step === 1) out += attack([q[7][0], q[7][1] - 10], mid(2, 3), -95) + '<text class="lab" x="' + f2(q[5][0]) + '" y="58" text-anchor="middle">' + (vi ? "OH ở 2′" : "the OH at 2′") + "</text>";
      if (v.step === 3) out += attack([q[2][0] + 6, q[2][1] + 10], mid(8, 9), 65) + '<text class="lab" x="' + f2(q[2][0] + 30) + '" y="180" text-anchor="middle">' + (vi ? "OH ở 3′" : "the OH at 3′") + "</text>";
      return out + '<text class="lab" x="12" y="22">' + (vi ? ["trước khi cắt", "bước 1: tấn công", "sau bước 1", "bước 2: tấn công", "sau bước 2"] : ["before", "step 1: the attack", "after step 1", "step 2: the attack", "after step 2"])[v.step] + "</text>";
    },
  };
})());
