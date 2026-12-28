/* M2, chapter 9: a sodium ion and a chloride ion leave the inside of one layer of salt and go to the end of its top row, one after the other.
   Each ion moves in two steps: out of its place, then onto the surface. The still twin is figs/M2/m2-09-take-out-and-put-on-top.py. */
chbFigure("take-out-and-put-on-top", (function () {
  var W = 440, H = 330, S = 46, X = 59, Y = 276, WARM = "#C2410C", COOL = "#1E6091";
  var GONE = [[2, 2], [5, 2]], NEW = [[3, 5], [4, 5]];
  function at(i, j) { return [X + S * i, Y - S * j]; }
  function ball(p, plus, ghost, ring) {
    var r = (plus ? 0.36 : 0.59) * S, ink = plus ? WARM : COOL, q = 'cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" ';
    if (ghost) return "<circle " + q + 'r="' + r + '" style="fill:var(--bg, #fff);stroke:' + ink + '" stroke-width="2" stroke-dasharray="4 3"/>';
    return "<circle " + q + 'r="' + r + '" style="fill:color-mix(in srgb, ' + ink + (plus ? " 45%" : " 20%") + ", var(--bg, #fff));stroke:" + ink + '" stroke-width="1.4"/>' +
      (ring ? "<circle " + q + 'r="' + (r + 2.5) + '" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2.4"/>' : "") +
      '<text class="lab" text-anchor="middle" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 5).toFixed(1) + '">' + (plus ? "+" : "\u2212") + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var na = v.step >= 1 ? 1 : 0, cl = v.step >= 3 ? 1 : 0;
      return { na: na, cl: cl, inside: cl - na, say: ["perfect", "out", "alone", "both", "built"][v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", big = "", small = "", over = "", i, j, k, p, q;
      function put(p, plus, ghost, ring) { var b = ball(p, plus, ghost, ring); if (plus) small += b; else big += b; }
      for (j = 0; j < 6; j++) for (i = 0; i < (j === 5 ? 3 : 8); i++) {
        k = j === 2 && i === 2 ? 0 : j === 2 && i === 5 ? 1 : -1;
        put(at(i, j), (i + j) % 2 === 0, k >= 0 && v.step > 2 * k, false);
      }
      for (k = 0; k < 2; k++) {
        p = at(GONE[k][0], GONE[k][1]); q = at(NEW[k][0], NEW[k][1]);
        if (v.step === 2 * k + 1) over += ball([(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], k === 0, false, true);
        else if (v.step > 2 * k + 1) over += ball(q, k === 0, false, true);
        else over += ball(p, k === 0, false, true);
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + big + small + over +
        '<text class="lab" text-anchor="end" x="432" y="324">' + (vi ? "một lớp của một tinh thể muối lí tưởng" : "one layer of an ideal crystal of salt") + "</text>";
    },
  };
})());
