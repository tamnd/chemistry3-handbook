/* M2, chapter 6: the upper half of an ideal piece of salt moves to the side at a fixed height, and the energy between the halves changes sign.
   Push and clouds from Tosi and Fumi, pull from a sum of waves. The still twin is figs/M2/m2-06-why-salt-splits-flat.py. */
chbFigure("one-step-aside", (function () {
  var W = 460, H = 310, S = 36, EV = 96.485, WARM = "#B45309", COOL = "#1D4ED8", GREEN = "#0F6868", RED = "#BE123C";
  var PUSH = { pp: 424.097, mm: 3488.998, pm: 1256.31 }, SIX = { pp: 1.05, mm: 72.5, pm: 7.0 }, EIGHT = { pp: 0.499, mm: 145.427, pm: 8.676 };
  function parts(x) {
    var push = 0, clouds = 0, pull = 0, m, i, j, k, n, q, w, d, wave;
    function add(key, f) { push += f * PUSH[key] * Math.exp(-3.1545 * d) * EV; clouds -= f * (SIX[key] / Math.pow(d, 6) + EIGHT[key] / Math.pow(d, 8)) * EV; }
    for (m = 1; m < 12; m++) {
      n = Math.min(m, 12 - m);
      for (i = -8; i <= 8; i++) for (j = -8; j <= 8; j++) {
        d = 2.82 * Math.sqrt((i + x) * (i + x) + j * j + m * m);
        if ((i + j + m) % 2) add("pm", n); else { add("pp", n / 2); add("mm", n / 2); }
      }
      wave = 0;
      for (k = 1; k < 10; k += 2) for (q = 1; q < 10; q += 2) { w = Math.PI * Math.sqrt(k * k + q * q); wave += 8 * Math.PI / w * Math.cos(Math.PI * k * x) * Math.exp(-w * m); }
      pull += n * (m % 2 ? -1 : 1) * wave * 138935 / 282;
    }
    return { push: push, clouds: clouds, pull: pull, all: push + clouds + pull };
  }
  var line = "", n;
  function gx(x) { return 296 + 140 * x; }
  function gy(e) { return 165 - 2.2 * e; }
  for (n = 0; n <= 20; n++) line += (n ? "L" : "M") + gx(n / 20).toFixed(1) + " " + gy(parts(n / 20).all).toFixed(1);
  function ball(x, y, plus) {
    var ink = plus ? WARM : COOL, r = (plus ? 0.28 : 0.44) * S, q = 'cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ';
    return "<circle " + q + 'r="' + r.toFixed(1) + '" style="fill:color-mix(in srgb, ' + ink + ' 40%, var(--bg, #fff));stroke:' + ink + '" stroke-width="1.4"/>' +
      '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + (y + 5).toFixed(1) + '">' + (plus ? "+" : "\u2212") + "</text>";
  }
  function word(x, y, s, anchor) { return '<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + x + '" y="' + y + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var a = parts(v.shift); a.say = a.all < -3 ? "holds" : a.all < 8 ? "edge" : "apart"; return a; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = "", i, j;
      for (j = 0; j < 4; j++) for (i = 0; i < 6; i++) s += ball(22 + S * (i + (j > 1 ? v.shift : 0)), 220 - S * j, (i + j) % 2 === 0);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + s +
        '<line x1="4" y1="166" x2="252" y2="166" stroke-width="1.4" stroke-dasharray="5 4" style="stroke:' + RED + '"/>' +
        '<line class="grid" x1="296" y1="40" x2="296" y2="225"/><line class="grid" x1="296" y1="165" x2="440" y2="165"/>' + word(290, 170, "0", "end") + word(290, 82, "40", "end") +
        '<path d="' + line + '" fill="none" stroke-width="2.4" style="stroke:color-mix(in srgb, ' + GREEN + ' 78%, var(--ink, #1a1a1a))"/>' +
        '<circle cx="' + gx(v.shift).toFixed(1) + '" cy="' + gy(m.all).toFixed(1) + '" r="5" fill="' + GREEN + '"/>' +
        word(364, 24, vi ? "năng lượng (kJ/mol)" : "energy (kJ/mol)") + word(296, 244, "0") + word(436, 244, "1") + word(366, 266, vi ? "độ dời (bước)" : "shift (steps)") +
        word(128, 266, vi ? "hai nửa của một miếng muối" : "two halves of a piece of salt");
    },
  };
})());
