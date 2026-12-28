/* B3, chapter 12: the melting temperatures of the two primers of Table H against the salt. The sums of enthalpy (kcal/mol) and entropy
   (cal/(mol K)) are those of SantaLucia 1998, added up in figs/B3/_b3_numbers.py. The still twin is figs/B3/b3-12-salt-under-two-arrows.py. */
chbFigure("salt-under-two-arrows", (function () {
  var W = 440, H = 300, X0 = 48, Y0 = 246, GW = 372, GH = 196, LOW = 35, HIGH = 85, GAS = 1.98720426;
  var ARROWS = [{ h: -154.4, s: -416.2, n: 20, ink: "#C2410C" }, { h: -145.5, s: -390.2, n: 19, ink: "#2563EB" }];
  function melt(a, salt, um) { return 1000 * a.h / (a.s + 0.368 * (a.n - 1) * Math.log(salt) + GAS * Math.log(um * 1e-6 / 4)) - 273.15; }
  function X(p) { return X0 + GW * (p + 2) / 2; }
  function Y(a) { return Y0 - GH * (a - LOW) / (HIGH - LOW); }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var salt = Math.pow(10, v.salt), um = Math.pow(10, v.strands), a = melt(ARROWS[0], salt, um), b = melt(ARROWS[1], salt, um);
      return { water: salt, strand: um, right: a, left: b, say: v.salt < -1.5 ? "little" : v.salt > -0.5 ? "much" : Math.abs(v.strands) > 0.75 ? "strands" : "page" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 40; k <= 80; k += 10) out += '<line class="grid" x1="' + X0 + '" x2="' + (X0 + GW) + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/>' + text(X0 - 7, Y(k) + 4, k, "end");
      [[-2, "0.01"], [Math.log10(0.05), "0.05"], [-1, "0.1"], [Math.log10(0.5), "0.5"], [0, "1"]].forEach(function (p) {
        out += '<line class="axis" x1="' + X(p[0]).toFixed(1) + '" x2="' + X(p[0]).toFixed(1) + '" y1="' + Y0 + '" y2="' + (Y0 + 5) + '"/>' + text(X(p[0]), Y0 + 20, vi ? p[1].replace(".", ",") : p[1]);
      });
      out += '<path class="axis" fill="none" d="M' + X0 + " " + (Y0 - GH) + "V" + Y0 + "H" + (X0 + GW) + '"/>' + text(X0 + GW / 2, 290, vi ? "muối, mol/L" : "salt, mol/L")
        + text(10, 22, vi ? "nhiệt độ nóng chảy, °C" : "melting temperature, °C", "start");
      ARROWS.forEach(function (a, i) {
        var d = [];
        for (var p = -20; p <= 0; p++) d.push(X(p / 10).toFixed(1) + " " + Y(melt(a, Math.pow(10, p / 10), m.strand)).toFixed(1));
        out += '<path fill="none" stroke-width="2.6"' + (i ? ' stroke-dasharray="5 5" ' : " ") + mix("stroke", a.ink) + ' d="M' + d.join("L") + '"/>';
        out += '<circle r="' + (i ? 4 : 7) + '" cx="' + X(v.salt).toFixed(1) + '" cy="' + Y(i ? m.left : m.right).toFixed(1) + '" ' + mix("fill", a.ink) + "/>";
        out += '<path fill="none" stroke-width="2.6"' + (i ? ' stroke-dasharray="5 5" ' : " ") + mix("stroke", a.ink) + ' d="M262 ' + (204 + 20 * i) + 'h30"/>'
          + text(300, 208 + 20 * i, vi ? ["mồi sang phải", "mồi sang trái"][i] : ["arrow to the right", "arrow to the left"][i], "start");
      });
      return out;
    },
  };
})());
