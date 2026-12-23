/* S14, chapter 12: the thirty substances at one temperature. Each row is one structure. The numbers are data/S14/thirty-substances:
   label, structure, melts at, boils at, and 1 when the substance breaks up. Without a melting point the solid goes to gas. The still
   twin is figs/S14/s14-12-melting-of-thirty.py. */
chbFigure("slide-the-temperature", (function () {
  var W = 470, H = 250, INK = ["#1D4ED8", "#B45309", "#0D9488", "#4B5563", "#86198F"];
  var ALL = [
    ["N₂", 0, -210, -196, 0],
    ["CH₄", 0, -183, -162, 0],
    ["CO₂", 0, null, -78, 0],
    ["NH₃", 0, -78, -33, 0],
    ["CH₃OH", 0, -98, 65, 0],
    ["H₂O", 0, 0, 100, 0],
    ["S₈", 0, 115, 445, 0],
    ["I₂", 0, 114, 184, 0],
    ["sugar", 0, 186, null, 1],
    ["SnCl₄", 0, -33, 114, 0],
    ["AlCl₃", 4, null, 180, 0],
    ["NaCl", 1, 801, 1465, 0],
    ["KCl", 1, 770, 1407, 0],
    ["KBr", 1, 734, 1435, 0],
    ["NaF", 1, 996, 1704, 0],
    ["CaF₂", 1, 1418, 2500, 0],
    ["MgO", 1, 2852, 3600, 0],
    ["AgCl", 1, 455, 1547, 0],
    ["NH₄Cl", 1, null, 338, 0],
    ["Hg", 2, -39, 357, 0],
    ["Ga", 2, 30, 2400, 0],
    ["Na", 2, 98, 881, 0],
    ["Al", 2, 660, 2327, 0],
    ["Cu", 2, 1083, 2595, 0],
    ["Fe", 2, 1538, 2861, 0],
    ["W", 2, 3410, 5900, 0],
    ["C", 3, null, 3642, 0],
    ["Si", 3, 1410, 3265, 0],
    ["SiO₂", 3, 1710, 2230, 0],
    ["SiC", 3, null, 2600, 1]
  ];
  var ROW = { en: ["molecules", "ions", "metal", "giant", "between"], vi: ["phân tử", "ion", "kim loại", "mạng", "ở giữa"] };
  var KEY = { en: ["solid", "liquid", "gas", "broken up"], vi: ["rắn", "lỏng", "khí", "đã phân huỷ"] };

  function state(s, t) {                              // 0 solid, 1 liquid, 2 gas, 3 broken up
    var melts = s[2], gas = s[3];
    if (s[4]) return t < (gas === null ? melts : gas) ? 0 : 3;
    if (gas !== null && t >= gas) return 2;
    return melts !== null && t >= melts ? 1 : 0;
  }
  function chip(x, y, w, h, word, hex, st) {
    var fill = ' fill="' + hex + '" fill-opacity="' + [0.85, 0.22, 0, 0][st] + '"', dash = st === 2 ? ' stroke-dasharray="3 3"' : st === 3 ? ' stroke-dasharray="1 3"' : "";
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="4" stroke="' + hex + '" stroke-width="1.2"' + fill + dash + "/>" +
      '<text class="lab" x="' + (x + w / 2) + '" y="' + (y + h / 2 + 4) + '" text-anchor="middle" style="font-size:' + (w < 40 && word.length > 4 ? 9 : 11) + 'px' + (st === 0 ? ";fill:#fff" : "") + '">' + word + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = [0, 0, 0, 0], mol = 0, ion = 0, st = ALL.map(function (s) {
        var k = state(s, v.t);
        n[k] += 1;
        if (k === 0 && s[1] === 0) mol += 1;
        if (k === 0 && s[1] === 1) ion += 1;
        return k;
      });
      return { st: st, solid: n[0], liquid: n[1], gas: n[2], broken: n[3],
        say: n[0] === 0 ? "none" : v.t < -39 ? "cold" : mol > 0 ? "early" : ion === 8 ? "gap" : ion > 0 ? "middle" : "last" };
    },
    draw: function (v, m, t) {
      var L = t.lang === "vi" ? "vi" : "en", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], at = [0, 0, 0, 0, 0];
      ROW[L].forEach(function (w, i) { out.push('<text class="lab" x="12" y="' + (32 + 40 * i) + '">' + w + "</text>"); });
      ALL.forEach(function (s, i) {
        var k = s[1], x = 82 + 38 * at[k];
        at[k] += 1;
        out.push(chip(x, 14 + 40 * k, 35, 28, s[0] === "sugar" && L === "vi" ? "đường" : s[0], INK[k], m.st[i]));
      });
      KEY[L].forEach(function (w, i) { out.push(chip(82 + 92 * i, 216, 86, 24, w, "#4B5563", i)); });
      return out.join("");
    },
  };
})());
