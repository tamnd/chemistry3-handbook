/* P3, chapter 3: the loop elements, ammonia, nitrogen with water. The heat of burning is slid, and the level of ammonia follows.
   The left part is to scale, the right part is the piece round the level of ammonia, larger. See figure.yaml. */
chbFigure("p3-table-loop", (function () {
  var W = 440, H = 260, WATER = 1.5 * -285.83, TABLE = -45.94, ERR = 0.35, HEAT = "#BE123C", WORK = "#1D4ED8";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function y(h) { return 34 + 190 * h / WATER; }
  function arrow(x, a, b, hex) {
    var s = b > a ? -1 : 1;
    return '<line x1="' + x + '" y1="' + a.toFixed(1) + '" x2="' + x + '" y2="' + (b + 5 * s).toFixed(1) + '" stroke-width="2.4" style="' + ink("stroke", hex) + '"/>' +
      '<polygon points="' + x + "," + b.toFixed(1) + " " + (x - 4.5) + "," + (b + 10 * s).toFixed(1) + " " + (x + 4.5) + "," + (b + 10 * s).toFixed(1) + '" style="' + ink("fill", hex) + '"/>';
  }
  function level(x0, x1, v) { return '<line class="line" x1="' + x0 + '" y1="' + v.toFixed(1) + '" x2="' + x1 + '" y2="' + v.toFixed(1) + '" style="stroke-width:2.4"/>'; }
  function word(x, v, s, hex, anchor) {
    return '<text class="lab" x="' + x + '" y="' + v.toFixed(1) + '"' + (anchor ? ' text-anchor="' + anchor + '"' : "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var value = v.heat + WATER, d = value - TABLE;
      return { value: value, away: 100 * Math.abs(d / TABLE), say: Math.abs(d) <= ERR ? "table" : d > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = y(m.value), k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function n(x) { var s = Math.abs(x).toFixed(1); return (x < 0 ? "\u2212" : "") + (vi ? s.replace(".", ",") : s); }
      function r(h) { return 34 + 190 * (-36 - h) / 20; }
      out += level(10, 250, y(0)) + level(130, 250, a) + level(10, 250, y(WATER));
      out += word(10, y(0) - 9, vi ? "các nguyên tố: ½ N₂ + 3/2 H₂" : "the elements: ½ N₂ + 3/2 H₂") + word(250, a + 16, "NH₃(g)", null, "end");
      out += word(130, y(WATER) + 18, "½ N₂ + 3/2 H₂O(l)", null, "middle");
      out += arrow(36, y(0), y(WATER), "#475569") + word(44, 150, n(WATER), "#475569");
      out += arrow(150, a, y(WATER), HEAT) + word(158, 166, n(-v.heat), HEAT) + word(158, 183, vi ? "đo được" : "measured", HEAT);
      out += arrow(130, y(0), a, WORK) + word(122, (y(0) + a) / 2 + 5, n(m.value), WORK, "end");
      /* the piece round ammonia */
      out += '<rect x="330" y="' + r(TABLE + ERR).toFixed(1) + '" width="80" height="' + (r(TABLE - ERR) - r(TABLE + ERR)).toFixed(1) + '" style="' + ink("fill", WORK) + ';fill-opacity:0.3"/>';
      out += '<line class="axis" x1="330" y1="' + r(-37) + '" x2="330" y2="' + r(-55) + '"/>';
      for (k = -55; k <= -37; k += 1) {
        out += '<line class="axis" x1="' + (k % 5 ? 326 : 322) + '" y1="' + r(k) + '" x2="330" y2="' + r(k) + '"/>';
        if (k % 5 === 0) out += '<text class="num" x="317" y="' + (r(k) + 4) + '" text-anchor="end">' + n(k).replace(/[.,]0$/, "") + "</text>";
      }
      out += word(338, r(TABLE) - 9, vi ? "bảng" : "the table", WORK);
      out += '<line x1="330" y1="' + r(m.value).toFixed(1) + '" x2="410" y2="' + r(m.value).toFixed(1) + '" stroke-width="3" style="' + ink("stroke", HEAT) + '"/>';
      return out + '<text class="num" x="365" y="' + (H - 12) + '" text-anchor="middle">' + (vi ? "NH₃, phóng to" : "NH₃, made larger") + "</text>";
    },
  };
})());
