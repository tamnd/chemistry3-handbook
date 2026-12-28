/* E3, chapter 14: a thousand people as dots. Dark: ill without the food too. Red: added by the food. Open green: spared by it. */
chbFigure("risk-in-a-thousand", (function () {
  var W = 400, H = 268, COLS = 40, STEP = 9.6, X0 = 12.8, Y0 = 12, DARK = "#1F2328", MORE = "#C2123F", LESS = "#0F766E";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function among(n, vi) { return vi ? String(n).replace(/(\d\d)(\d{3})$/, "$1\u202f$2") : n.toLocaleString("en-US"); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ill = v.risk * v.ratio, gap = ill - v.risk, size = Math.abs(gap);
      return { ill: ill, gap: gap, say: size < 1e-9 ? "same" : gap < 0 ? "less" : size < 1 ? "tiny" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], low = Math.min(v.risk, m.ill), top = Math.max(v.risk, m.ill), k, x, y, part, hex, a;
      for (k = 0; k < 1000; k++) {
        x = X0 + STEP * (k % COLS);
        y = Y0 + STEP * Math.floor(k / COLS);
        hex = m.gap < 0 ? LESS : MORE;
        if (k + 1 <= low + 1e-9) out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" style="' + ink("fill", DARK) + '"/>');
        else {
          part = Math.min(1, top - k) - Math.max(0, low - k);      // the part of this dot that the food changes
          out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.2" stroke-width="' + (part > 1e-9 ? 1.6 : 0.7) + '" style="fill:none;' + ink("stroke", part > 1e-9 ? hex : "#888888") + '"/>');
          if (part > 0.999 && m.gap > 0) out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.5" style="' + ink("fill", hex) + '"/>');
          else if (part > 1e-9 && m.gap > 0) {
            a = part * 2 * Math.PI;
            out.push('<path d="M' + x.toFixed(2) + " " + y.toFixed(2) + "v-3.5A3.5 3.5 0 " + (a > Math.PI ? 1 : 0) + " 1 " + (x + 3.5 * Math.sin(a)).toFixed(2) + " " + (y - 3.5 * Math.cos(a)).toFixed(2) + 'z" style="' + ink("fill", hex) + '"/>');
          }
        }
      }
      out.push('<text class="lab" x="10" y="261">' + (vi ? "một nghìn người" : "a thousand people") + "</text>");
      out.push('<text class="lab" x="390" y="261" text-anchor="end" style="' + ink("fill", m.gap < 0 ? LESS : MORE) + '">' +
        (m.say === "same" ? (vi ? "không thêm, không bớt" : "none more, none fewer")
          : (vi ? (m.gap < 0 ? "bớt" : "thêm") + " 1 người trong " : "one ") + (vi ? "" : (m.gap < 0 ? "fewer" : "more") + " among ") + among(Math.round(1000 / Math.abs(m.gap)), vi)) + "</text>");
      return out.join("");
    },
  };
})());
