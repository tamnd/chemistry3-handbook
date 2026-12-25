/* E2, chapter 6: four swings of N2 and CO2, step by step; see figure.yaml. The middle of the two O atoms and the C atom move so that the middle
   of the mass stays where it is, with 16 for O and 12 for C. */
chbFigure("how-co2-moves", (function () {
  var W = 460, H = 280, CX = 230, CY = 122, BOND = 92, OX = "#C30503", CA = "#44474D", NI = "#0554CC", BLUE = "#1D4ED8", RED = "#C2410C", GREY = "#6B7280";
  var NAMES = {
    en: ["nitrogen: longer and shorter", "both O go out, both go in", "C bends out of the line", "one O goes out, the other goes in"],
    vi: ["nitrogen: dài ra rồi ngắn lại", "cả hai O ra, rồi cả hai O vào", "C lệch khỏi đường thẳng", "một O đi ra, O kia đi vào"]
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function ball(x, y, r, hex, name, f2) {
    return '<circle class="atom" fill="' + hex + '" cx="' + f2(x) + '" cy="' + f2(y) + '" r="' + r + '"/><text class="symbol" x="' + f2(x) + '" y="' + f2(y + 5) + '" font-size="15" fill="#FFFFFF" text-anchor="middle">' + name + "</text>";
  }
  function dash(x, y, f2) { return '<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="24" fill="none" stroke-width="1" stroke-dasharray="3 3" ' + ink("stroke", GREY) + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.sin(v.time * Math.PI / 12), far = v.swing === 3 ? 0.4 * 1.375 * s : v.swing === 4 ? 0.24 * 1.375 * s : 0;      // 1 + 12/32 = 1.375
      if (Math.abs(far) < 1e-12) far = 0;
      return { apart: 100 * Math.abs(far), signed: far, s: s, say: v.swing === 1 ? "nitrogen" : v.swing === 2 ? "even" : far === 0 ? "rest" : v.swing === 3 ? "bend" : "side" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, s = m.s, k = v.swing, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x, y, a, i, d = "";
      out += text(CX, 28, NAMES[vi ? "vi" : "en"][k - 1]);
      if (k === 1) {
        a = 0.5 * BOND * (1 + 0.24 * s);
        out += dash(CX - 0.5 * BOND, CY, f2) + dash(CX + 0.5 * BOND, CY, f2) + ball(CX - a, CY, 24, NI, "N", f2) + ball(CX + a, CY, 24, NI, "N", f2);
      } else {
        x = k === 4 ? 0.24 * s * BOND : 0;                                                       // C to the right, both O to the left
        y = k === 3 ? 0.4 * s * BOND : 0;                                                        // C up, both O down
        a = BOND * (k === 2 ? 1 + 0.2 * s : 1);
        for (i = -1; i < 2; i++) out += dash(CX + i * BOND, CY, f2);
        out += ball(CX - a - 0.375 * x, CY + 0.375 * y, 24, OX, "O", f2) + ball(CX + a - 0.375 * x, CY + 0.375 * y, 24, OX, "O", f2) + ball(CX + x, CY - y, 24, CA, "C", f2);
      }
      if (m.signed !== 0) {                                                                      // the arrow of the dipole moment, from the minus to the plus
        a = 130 * m.signed; i = (a > 0 ? 1 : -1) * Math.min(10, Math.abs(a));
        if (k === 3) out += '<line x1="390" y1="' + f2(CY + a / 2) + '" x2="390" y2="' + f2(CY - a / 2 + 0.8 * i) + '" stroke-width="4" ' + ink("stroke", BLUE) + '/><path ' + ink("fill", BLUE) + ' d="M390 ' + f2(CY - a / 2) + "L383 " + f2(CY - a / 2 + i) + "L397 " + f2(CY - a / 2 + i) + 'Z"/>';
        else out += '<line x1="' + f2(CX - a / 2) + '" y1="66" x2="' + f2(CX + a / 2 - 0.8 * i) + '" y2="66" stroke-width="4" ' + ink("stroke", BLUE) + '/><path ' + ink("fill", BLUE) + ' d="M' + f2(CX + a / 2) + " 66L" + f2(CX + a / 2 - i) + " 59L" + f2(CX + a / 2 - i) + ' 73Z"/>';
      }
      if (k > 2) {
        for (i = 0; i <= 160; i++) d += (i ? "L" : "M") + f2(110 + 1.5 * i) + " " + f2(232 + 9 * Math.sin(i * Math.PI / 10));
        out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", RED) + ' d="' + d + '"/>';
      }
      return out + text(CX, k > 2 ? 212 : 236, k > 2 ? (vi ? "ánh sáng hồng ngoại có chỗ để kéo" : "infrared light has something to pull on") : (vi ? "ánh sáng không có gì để kéo" : "light finds nothing to pull on")) +
        text(CX, 266, k === 1 ? "" : (vi ? "vạch ở " : "band at ") + [0, 0, 1333, 667, 2349][k] + " cm⁻¹" + (k === 2 ? (vi ? ", không thấy trong hồng ngoại" : ", not in the infrared") : ""));
    }
  };
})());
