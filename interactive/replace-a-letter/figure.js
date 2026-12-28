/* F6, chapter 8: the type of water with two places, and one of four pieces in each. See figure.yaml. */
chbFigure("replace-a-letter", (function () {
  var W = 440, H = 210, BLUE = "#1D4ED8", PIECES = [["H", 0, 1], ["CH3", 1, 3], ["C2H5", 2, 5], ["C2H3O", 2, 3]];
  var NAMES = { water: ["water", "nước"], alcohol: ["alcohol", "rượu"], acid: ["acid", "acid"], ether: ["ether", "ether"], ester: ["ester", "ester"], anhydride: ["anhydride", "acid anhydride"] };

  function family(a, b) {
    var low = Math.min(a, b), high = Math.max(a, b);
    if (high === 1) return "water";
    if (low === 4) return "anhydride";
    if (low === 1) return high === 4 ? "acid" : "alcohol";
    return high === 4 ? "ester" : "ether";
  }
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="3" font-size="75%">$1</tspan><tspan dy="-3">\u200b</tspan>'); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = PIECES[v.up - 1], b = PIECES[v.down - 1];
      return { letters: (v.up > 1 ? 1 : 0) + (v.down > 1 ? 1 : 0), carbon: a[1] + b[1], hydrogen: a[2] + b[2], say: family(v.up, v.down) };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = t.lang === "vi" ? 1 : 0;
      [[v.up, 78], [v.down, 132]].forEach(function (p) {
        out.push('<text class="lab" x="92" y="' + (p[1] + 6) + '" text-anchor="end" style="font-size:22px' + (p[0] > 1 ? ";" + ink("fill", BLUE) : "") + '">' + small(PIECES[p[0] - 1][0]) + "</text>");
      });
      out.push('<path class="line" fill="none" d="M102 62 Q112 64 112 76 L112 94 Q112 103 121 105 Q112 107 112 116 L112 134 Q112 146 102 148"/>');
      out.push('<text class="lab" x="130" y="113" style="font-size:22px">O</text>');
      out.push('<text class="lab" x="88" y="186" text-anchor="middle" style="font-size:16px;' + ink("fill", BLUE) + '">' + NAMES[m.say][n] + "</text>");
      var x0 = 236, y0 = 34, w = 49, h = 40;
      PIECES.forEach(function (p, i) {
        out.push('<text class="lab" x="' + (x0 + (i + 0.5) * w) + '" y="24" text-anchor="middle" style="font-size:12px">' + small(p[0]) + "</text>");
        out.push('<text class="lab" x="' + (x0 - 6) + '" y="' + (y0 + (i + 0.5) * h + 4) + '" text-anchor="end" style="font-size:12px">' + small(p[0]) + "</text>");
        PIECES.forEach(function (q, j) {
          var here = Math.min(v.up, v.down) === i + 1 && Math.max(v.up, v.down) === j + 1, same = j >= i && family(i + 1, j + 1) === m.say;
          var look = j < i ? "fill:none;stroke-width:0.4" : (here ? ink("fill", BLUE) : same ? ink("fill", BLUE) + ";fill-opacity:0.22" : "fill:none") + ";stroke-width:0.9";
          out.push('<rect x="' + (x0 + j * w + 2) + '" y="' + (y0 + i * h + 2) + '" width="' + (w - 4) + '" height="' + (h - 4) + '" rx="3" style="' + look + ";" + ink("stroke", j < i ? "#CBD2DA" : "#5A6470") + '"/>');
        });
      });
      return out.join("");
    },
  };
})());
