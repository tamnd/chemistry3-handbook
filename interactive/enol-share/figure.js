/* O2, chapter 6: the share of enol in seven surroundings, and ethanal. The still twin is figs/O2/o2-06-enol-share.py. */
chbFigure("enol-share", (function () {
  var W = 420, H = 206, RT10 = 5.708, BLUE = "#1D4ED8", BROWN = "#B45309", X0 = 40, X1 = 380;
  var LIST = [[42, "pentane-2,4-dione in cyclohexane", "pentane-2,4-dione trong cyclohexane"], [11.7, "pentane-2,4-dione as a gas", "pentane-2,4-dione ở thể khí"],
    [10, "pentane-2,4-dione in toluene", "pentane-2,4-dione trong toluene"], [7.2, "pentane-2,4-dione in tetrahydrofuran", "pentane-2,4-dione trong tetrahydrofuran"],
    [5.7, "pentane-2,4-dione in deuterated chloroform", "pentane-2,4-dione trong chloroform chứa deuterium"], [2, "pentane-2,4-dione in dimethyl sulfoxide", "pentane-2,4-dione trong dimethyl sulfoxide"],
    [0.23, "pentane-2,4-dione in water", "pentane-2,4-dione trong nước"], [5.8e-7, "ethanal in water", "ethanal trong nước"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = LIST[v.pick - 1][0];
      return { enol: 100 * K / (1 + K), energy: -RT10 * Math.log10(K), say: K > 6.5 ? "most" : K > 1 ? "many" : K > 0.01 ? "few" : "trace" };
    },
    draw: function (v, m, t) {
      var one = LIST[v.pick - 1], vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, anchor, hex, size) {
        out.push('<text class="lab" text-anchor="' + anchor + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + (size || 14) + "px;") : 'style="font-size:' + (size || 14) + 'px"') + ">" + s + "</text>");
      }
      var wide = X1 - X0, cut = X0 + wide * m.enol / 100;
      text(210, 24, one[1 + vi], "middle", "", 15);
      out.push('<rect x="' + X0 + '" y="54" width="' + t.f2(cut - X0) + '" height="28" fill="' + BLUE + '" fill-opacity="0.85"/>');
      out.push('<rect x="' + t.f2(cut) + '" y="54" width="' + t.f2(X1 - cut) + '" height="28" fill="' + BROWN + '" fill-opacity="0.3"/>');
      out.push('<rect class="axis" x="' + X0 + '" y="54" width="' + wide + '" height="28"/>');
      text(X0, 47, "enol", "start", BLUE);
      text(X1, 47, vi ? "dạng keto" : "keto form", "end", BROWN);
      for (var n = 0; n <= 100; n += 25) {
        out.push('<line class="tick" x1="' + (X0 + wide * n / 100) + '" y1="82" x2="' + (X0 + wide * n / 100) + '" y2="87"/>');
        text(X0 + wide * n / 100, 101, n + " %", "middle", "", 12);
      }
      // the scale of the energy, from -15 to 40 kJ/mol
      function at(g) { return X0 + wide * (g + 15) / 55; }
      out.push('<line class="axis" x1="' + X0 + '" y1="152" x2="' + X1 + '" y2="152"/>');
      for (var g = -10; g <= 40; g += 10) {
        out.push('<line class="tick" x1="' + t.f2(at(g)) + '" y1="152" x2="' + t.f2(at(g)) + '" y2="157"/>');
        text(at(g), 171, String(g).replace("-", "\u2212"), "middle", "", 12);
      }
      out.push('<line class="ref" x1="' + t.f2(at(0)) + '" y1="128" x2="' + t.f2(at(0)) + '" y2="152"/>');
      var low = m.energy < 0, hex = low ? BLUE : BROWN;
      out.push('<rect x="' + t.f2(Math.min(at(0), at(m.energy))) + '" y="141" width="' + t.f2(Math.abs(at(m.energy) - at(0))) + '" height="8" fill="' + hex + '" fill-opacity="0.75"/>');
      out.push('<circle cx="' + t.f2(at(m.energy)) + '" cy="145" r="5" ' + ink("fill", hex) + "/>");
      text(X0, 122, vi ? "enol thấp hơn" : "enol is lower", "start", BLUE, 12);
      text(X1, 122, vi ? "dạng keto thấp hơn" : "keto form is lower", "end", BROWN, 12);
      text(210, 192, vi ? "năng lượng từ dạng keto sang enol, kJ/mol" : "energy from keto form to enol, kJ/mol", "middle", "", 12);
      return out.join("");
    },
  };
})());
