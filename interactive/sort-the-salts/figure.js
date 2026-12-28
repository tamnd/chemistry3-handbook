/* I2, chapter 1: six known salts on the axis of the molar conductivity, and one salt that the reader takes from a closed list. The reader
   says how many ions it has, and the figure compares with the groups of 1893 and with the bracket. See figure.yaml. */
chbFigure("sort-the-salts", (function () {
  var W = 460, H = 280, X0 = 18, X1 = 446, AXIS = 236, TOP = 34;
  var BLUE = "#1D4ED8", BROWN = "#B45309", RED = "#BE123C";
  var BANDS = { 0: [0, 12], 2: [94, 112], 3: [222, 273], 4: [394, 433], 5: [514, 532] };
  var KNOWN = [["[Co(NO2)3(NH3)3]", 7.43, BLUE], ["K[Co(NO2)4(NH3)2]", 99.3, BLUE], ["[Co(CO3)(NH3)4]Br", 106.0, BLUE],
    ["K2[PtCl4]", 267.6, BROWN], ["[Co(NH3)6]Br3", 426.9, BLUE], ["[Pt(NH3)6]Cl4", 522.9, BROWN]];
  // formula, value of 1893
  var LIST = [["[CoBr(NH3)5]Br2", 257.6], ["[Co(NO2)(NH3)5]Br2", 236.8], ["[Pt(NH3)4]Cl2", 260.8], ["K2[PtCl6]", 256.8],
    ["[PtCl2(NH3)4]Cl2", 228.9], ["K[PtCl3(NH3)]", 106.8], ["[Co(NH3)5(H2O)]Br3", 412.9], ["[Co(NH3)4(H2O)2]Br3", 399.5],
    ["cis-[PtCl2(NH3)2]", 1.17], ["trans-[PtCl4(NH3)2]", 3.52]];

  function at(mu) { return X0 + (X1 - X0) * mu / 560; }
  function low(s) { return s.replace(/([A-Za-z)\]])(\d+)/g, function (_, a, n) { return a + n.split("").map(function (d) { return "₀₁₂₃₄₅₆₇₈₉"[d]; }).join(""); }); }
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function group(mu) { return +Object.keys(BANDS).filter(function (n) { return mu >= BANDS[n][0] && mu <= BANDS[n][1]; })[0]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = LIST[v.salt - 1], n = group(s[1]), say = v.ions === 1 ? "one" : v.ions < n ? "more" : v.ions > n ? "fewer" : n ? "fits" : "bare";
      return { mu: s[1], say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s = LIST[v.salt - 1], k, x, left;
      Object.keys(BANDS).forEach(function (n) {
        var a = at(BANDS[n][0]), b = at(BANDS[n][1]), on = +n === v.ions;
        out.push('<rect x="' + a.toFixed(1) + '" y="' + TOP + '" width="' + (b - a).toFixed(1) + '" height="' + (AXIS - TOP) + '" fill="' + (on ? RED : "#94A3B8") + '" fill-opacity="' + (on ? 0.16 : 0.28) + '"/>',
          on ? '<rect x="' + a.toFixed(1) + '" y="' + (TOP - 5) + '" width="' + (b - a).toFixed(1) + '" height="5" fill="' + RED + '"/>' : "",
          word((a + b) / 2, 24, n, "middle", on ? "font-weight:bold;" + lit(RED) : ""));
      });
      out.push(word(at(168), 24, t.lang === "vi" ? "số ion" : "ions", "middle", "fill:#6B7280"));
      out.push('<line x1="' + X0 + '" y1="' + AXIS + '" x2="' + X1 + '" y2="' + AXIS + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>');
      for (k = 0; k <= 500; k += 100) {
        out.push('<line x1="' + at(k).toFixed(1) + '" y1="' + AXIS + '" x2="' + at(k).toFixed(1) + '" y2="' + (AXIS + 5) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>', word(at(k), AXIS + 20, k, "middle"));
      }
      out.push(word(W / 2, AXIS + 38, t.lang === "vi" ? "µ, theo đơn vị năm 1893" : "µ, in the unit of 1893", "middle"));
      KNOWN.concat([[s[0], s[1], RED]]).forEach(function (r, i) {
        var mine = i === 6, y = TOP + 18 + 25 * i + (mine ? 12 : 0);
        x = at(r[1]); left = r[1] > 290;
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y + '" r="' + (mine ? 6 : 4) + '" fill="' + r[2] + '"/>',
          word(x + (left ? -11 : 11), y + 5, low(r[0]), left ? "end" : "start", (mine ? "font-weight:bold;" : "") + lit(r[2])));
      });
      return out.join("");
    },
  };
})());
