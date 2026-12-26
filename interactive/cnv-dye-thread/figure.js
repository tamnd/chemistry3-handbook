/* T2, chapter 5: a thread of colour in a pipe of 15 mm. The rule of the drawing is the same as in figs/T2/t2-05-dye-thread.py. */
chbFigure("cnv-dye-thread", (function () {
  var W = 440, H = 190, LONG = 40, LEFT = 20, WIDE = 400, MID = 82, HALF = 34, STRANDS = 7;
  var NU = 1.002 / 998 * 1e-3, PIPE = 0.015, TURN = 2 * Math.PI;

  function chance(j, k) {
    var v = Math.sin(12.9898 * (j + 1) + 78.233 * (k + 1)) * 43758.5453;
    return v - Math.floor(v);
  }
  function wild(re, s) {
    var share, puff;
    if (re < 2100) { return 0; }
    if (re < 4000) {
      share = (re - 2100) / 1900;
      puff = 0.5 + 0.5 * Math.sin(TURN * (s / 15 - 0.35));
      return Math.max(0, Math.min(1, (puff - (1 - share)) / 0.25)) * Math.min(1, Math.max(0, (s - 5) / 4)) * (0.5 + 0.5 * share);
    }
    return Math.max(0, Math.min(1, (s - 3 - 10 * Math.sqrt(4000 / re)) / 6));
  }
  function strand(re, j) {
    var out = [], i, k, s, a, x, y, turn, n = 700;
    for (i = 0; i <= n; i++) {
      s = LONG * i / n; a = wild(re, s); x = 0; y = 0;
      for (k = 0; k < 4; k++) {
        turn = TURN * (s * (0.21 + 0.19 * k + 0.10 * chance(j, k)) + chance(j, k + 7));
        y += Math.sin(turn) * [0.42, 0.28, 0.2, 0.16][k];
        x += Math.cos(1.7 * turn) * [0.5, 0.42, 0.36, 0.3][k];
      }
      s += a * x;
      if (s >= 0 && s <= LONG) { out.push([s, 0.92 * a * Math.max(-1, Math.min(1, y))]); }
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var re = v.speed * PIPE / NU;
      return { re: re, say: re < 2100 ? "smooth" : re < 4000 ? "between" : "wild" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, n = m.re < 2100 ? 1 : STRANDS;
      var x = LEFT + WIDE * Math.log(m.re / 200) / Math.log(50), end = LEFT + WIDE, k, marks = [200, 1000, 10000];
      function px(re) { return LEFT + WIDE * Math.log(re / 200) / Math.log(50); }
      out.push('<text class="lab" x="' + LEFT + '" y="24" text-anchor="start">' + (vi ? "sợi màu trong ống 15 mm" : "a thread of colour in a pipe of 15 mm") + "</text>");
      out.push('<text class="lab" x="' + end + '" y="24" text-anchor="end">Re = ' + Math.round(m.re / 10) * 10 + "</text>");
      for (j = 0; j < n; j++) {
        out.push('<path class="path" style="stroke-width:' + (n === 1 ? 2 : 1) + '" d="M' + strand(m.re, j).map(function (p) {
          return t.f2(LEFT + WIDE * p[0] / LONG) + " " + t.f2(MID - 0.93 * HALF * p[1]);
        }).join("L") + '"/>');
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + (MID - HALF) + '" x2="' + end + '" y2="' + (MID - HALF) + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + (MID + HALF) + '" x2="' + end + '" y2="' + (MID + HALF) + '"/>');
      out.push('<rect class="fill-soft" x="' + t.f2(px(2100)) + '" y="140" width="' + t.f2(px(4000) - px(2100)) + '" height="16"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="156" x2="' + end + '" y2="156"/>');
      for (k = 0; k < 3; k++) {
        out.push('<line class="tick" x1="' + t.f2(px(marks[k])) + '" y1="156" x2="' + t.f2(px(marks[k])) + '" y2="161"/>');
        out.push('<text class="num" x="' + t.f2(px(marks[k])) + '" y="176" text-anchor="' + (k === 0 ? "start" : k === 2 ? "end" : "middle") + '">' + marks[k] + "</text>");
      }
      out.push('<text class="num" x="' + t.f2((px(2100) + px(4000)) / 2) + '" y="176" text-anchor="middle">' + (vi ? "2100 đến 4000" : "2100 to 4000") + "</text>");
      out.push('<circle class="dot" r="5" cx="' + t.f2(x) + '" cy="148"/>');
      return out.join("");
    },
  };
})());
