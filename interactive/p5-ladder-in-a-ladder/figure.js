/* P5, chapter 1: the energy levels of carbon monoxide in a window that gets lower and lower. See figure.yaml. */
chbFigure("p5-ladder-in-a-ladder", (function () {
  var TURN = "#0F766E", SHAKE = "#C2410C", JUMP = "#7E22CE", LOST = "#57606B", GREY = "#6B7280", HIGH = 180000, LIFTED = 64748.48, GONE = 113032.09;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, side, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + side + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function level(x, y, hex, width) { return '<line x1="' + f1(x) + '" y1="' + f1(y) + '" x2="' + f1(x + 84) + '" y2="' + f1(y) + '" stroke-width="' + width + '" style="' + ink("stroke", hex) + '"/>'; }
  function shaking(n) { return 2169.81358 * n - 13.28831 * n * (n + 1); }
  function turning(n) { return 1.92252933 * n * (n + 1) - 6.12e-6 * n * n * (n + 1) * (n + 1); }
  return {
    view: "0 0 476 260",
    model: function (v) {
      var times = Math.pow(10, v.zoom);
      return { times: times, top: HIGH / times, say: times < 8 ? "electrons" : times < 800 ? "shaking" : "turning" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="260"/>', k, e;
      function y(energy) { return 226 - 190 * energy / m.top; }
      function ladder(x, f, count, hex) {                       // steps that are too close for the eye run together
        var s = "", n;
        for (n = 0; n <= count; n++) { e = f(n); if (e <= m.top) s += level(x, y(e), hex, 1.2); }
        if (f(1) <= m.top && y(0) - y(f(1)) > 9) s += text(x + 88, y(f(1)) + 4, t.num(f(1), f(1) < 10 ? 1 : 0), "start", hex);
        return s;
      }
      if (GONE < m.top) out += '<rect x="66" y="36" width="84" height="' + f1(y(GONE) - 36) + '" fill-opacity="0.25" style="' + ink("fill", LOST) + '"/>' + text(154, y(GONE) + 4, t.num(113030, 0), "start", LOST);
      out += '<rect x="58" y="36" width="410" height="194" fill="none" stroke-width="1" style="' + ink("stroke", GREY) + '"/>';
      out += ladder(66, function (n) { return n * LIFTED; }, 1, JUMP) + ladder(204, shaking, 40, SHAKE) + ladder(342, turning, 60, TURN);
      for (k = 0; k < 3; k++) out += text([108, 246, 384][k], 248, [vi ? "electron" : "electrons", vi ? "dao động" : "shaking", vi ? "quay" : "turning"][k], "middle", [JUMP, SHAKE, TURN][k]);
      out += text(54, 230, "0", "end") + text(54, 44, t.num(m.top, 0), "end");
      return out + text(6, 18, vi ? "năng lượng trên trạng thái thấp nhất, cm⁻¹" : "energy above the lowest state, cm⁻¹", "start", GREY);
    }
  };
})());
