/* P3, chapter 4: the largest share of heat that can become work, against the temperature of the hot bath, for a cold bath of your choice. At the right 1000 J of heat, cut in two.
   See figure.yaml. */
chbFigure("share-of-work", (function () {
  var W = 400, H = 225, X0 = 42, X1 = 290, Y0 = 180, Y1 = 34, WORK = "#1D4ED8", COLD = "#0E7490", INK = "#5A6470";
  var WORDS = { en: ["hot bath, °C", "largest share, %", "work", "waste"], vi: ["nguồn nóng, °C", "hiệu suất lớn nhất, %", "công", "thải"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function share(hot, cold) { return 1 - (cold + 273.15) / (hot + 273.15); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.hot, v.cold);
      return { share: 100 * s, work: 1000 * s, waste: 1000 - 1000 * s, say: v.hot <= 120 ? "low" : v.hot < 500 ? "middle" : "high" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", cut;
      function x(c) { return X0 + (X1 - X0) * c / 1000; }
      function y(p) { return Y0 - (Y0 - Y1) * p / 100; }
      function text(px, py, a, how) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="' + (how || "middle") + '">' + a + "</text>"); }
      for (k = 0; k <= 100; k += 20) {
        o.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(k) + '" y2="' + y(k) + '" stroke-width="' + (k ? 0.6 : 1.4) + '" style="' + ink("stroke", INK) + '"/>');
        text(X0 - 6, y(k) + 4, k, "end");
      }
      for (k = 0; k <= 1000; k += 250) text(x(k), Y0 + 16, k);
      for (k = 0; k <= 120; k++) d += (k ? "L" : "M") + x(v.cold + (1000 - v.cold) * k / 120).toFixed(1) + " " + y(100 * share(v.cold + (1000 - v.cold) * k / 120, v.cold)).toFixed(1);
      o.push('<path d="' + d + '" fill="none" stroke-width="2.4" style="' + ink("stroke", WORK) + '"/>');
      o.push('<circle cx="' + x(v.hot).toFixed(1) + '" cy="' + y(m.share).toFixed(1) + '" r="6" stroke-width="2" style="' + ink("fill", WORK, 35) + ";" + ink("stroke", WORK) + '"/>');
      text((X0 + X1) / 2, Y0 + 36, w[0]); text(8, 17, w[1], "start");
      cut = Y0 - (Y0 - Y1) * m.share / 100;
      o.push('<rect x="322" y="' + cut.toFixed(1) + '" width="46" height="' + (Y0 - cut).toFixed(1) + '" stroke-width="1" style="' + ink("fill", WORK, 45) + ";" + ink("stroke", WORK) + '"/>');
      o.push('<rect x="322" y="' + Y1 + '" width="46" height="' + (cut - Y1).toFixed(1) + '" stroke-width="1" style="' + ink("fill", COLD, 25) + ";" + ink("stroke", COLD) + '"/>');
      text(345, 17, t.num(1000, 0) + " J"); text(345, Y1 + 18, w[3]); text(345, Y0 + 16, w[2]);
      return o.join("");
    },
  };
})());
