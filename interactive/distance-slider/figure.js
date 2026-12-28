/* A2, chapter 11: two protons pulled apart, and what is left of the effect. See figure.yaml. */
chbFigure("distance-slider", (function () {
  var W = 460, H = 300, X0 = 40, K = 62, EFFECT = "#1D4ED8", LAMP = "#B45309", FULL = 260;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, style, end) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (end ? ' text-anchor="' + end + '"' : "") + (style ? ' style="' + style + '"' : "") + ">" + s + "</text>"; }
  function ball(x) { return '<circle cx="' + x.toFixed(1) + '" cy="58" r="20" style="fill:#f1f5f9;stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>' + word(x, 63, "H", "fill:#1a1a1a", "middle"); }
  function bar(y, left, hex, name) {
    return word(X0 - 20, y - 8, name) + '<rect x="' + (X0 - 20) + '" y="' + y + '" width="' + FULL + '" height="26" style="fill:none;stroke:#6B7280;stroke-width:1"/>' +
      '<rect x="' + (X0 - 20) + '" y="' + y + '" width="' + (FULL * left / 100).toFixed(2) + '" height="26" style="' + ink("fill", hex) + '"/>' +
      word(X0 + FULL - 6, y + 19, left.toFixed(1), ink("fill", hex) + ";font-weight:bold");
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = 2 / v.r;
      return { effect: 100 * Math.pow(s, 6), lamp: 100 * s * s, say: v.r < 3.05 ? "near" : v.r < 4.05 ? "edge" : "gone" };
    },
    draw: function (v, m, t) {
      var b = X0 + K * v.r, vi = t.lang === "vi";
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<line x1="' + (X0 + 24) + '" y1="58" x2="' + (b - 24).toFixed(1) + '" y2="58" style="stroke:#6B7280;stroke-width:2.4;stroke-dasharray:3 4"/>' +
        ball(X0) + ball(b) + word((X0 + b) / 2, 34, v.r.toFixed(1) + " Å", "", "middle") +
        bar(140, m.effect, EFFECT, vi ? "Hiệu ứng, 1/r⁶" : "The effect, 1/r⁶") +
        bar(222, m.lamp, LAMP, vi ? "Ánh sáng của ngọn đèn, 1/r²" : "The light of a lamp, 1/r²"), t);
    }
  };
})());
