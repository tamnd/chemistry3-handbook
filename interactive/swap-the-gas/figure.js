/* S15, chapter 4: one litre of hydrogen beside one litre of another gas. The scales show the masses of the gases; see figure.yaml. */
chbFigure("swap-the-gas", (function () {
  var W = 440, H = 250, MARK = "#0F6868", GASES = [
    { en: "hydrogen", vi: "hydrogen", f: "H₂", g: 0.0813, d: 4, c: "#F5F6FA" },
    { en: "helium", vi: "helium", f: "He", g: 0.161, d: 3, c: "#EEF3FA" },
    { en: "methane", vi: "methane", f: "CH₄", g: 0.648, d: 3, c: "#EDEFF2" },
    { en: "ammonia", vi: "ammonia", f: "NH₃", g: 0.694, d: 3, c: "#EAF0FB" },
    { en: "nitrogen", vi: "nitrogen", f: "N₂", g: 1.131, d: 3, c: "#E8EEFC" },
    { en: "air", vi: "không khí", f: "", g: 1.169, d: 3, c: "#F1F6FA" },
    { en: "oxygen", vi: "oxygen", f: "O₂", g: 1.292, d: 3, c: "#FBF0EF" },
    { en: "carbon dioxide", vi: "carbon dioxide", f: "CO₂", g: 1.784, d: 3, c: "#EFEFEF" },
  ];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = GASES[v.gas - 1].g / GASES[0].g;
      return { times: d, molar: 2.016 * d, say: v.gas === 1 ? "same" : v.gas === 6 ? "mix" : v.gas === 8 ? "heavy" : "light" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      var line = ' stroke="#1a1a1a" stroke-width="1.3"', edge = ' style="stroke:var(--ink, #1a1a1a)" stroke-width="1.6"';
      function word(x, y, words, cls, more) { out += '<text class="' + (cls || "lab") + '" x="' + x + '" y="' + y + '" text-anchor="middle"' + (more || "") + ">" + words + "</text>"; }
      function side(x, g) {
        out += '<path d="M' + (x - 40) + " 142V58L" + (x - 13) + " 44V30H" + (x + 13) + "V44L" + (x + 40) + " 58V142Z" + '" fill="' + g.c + '"' + edge + "/>";
        out += '<rect x="' + (x - 17) + '" y="16" width="34" height="15" rx="3" fill="#9A9CA3"' + line + "/>";
        word(x, 106, g.f || (vi ? "hỗn hợp" : "a mixture"), "lab", ' style="fill:#1a1a1a"');
        out += '<rect x="' + (x - 56) + '" y="143" width="112" height="6" rx="2" fill="#A9ABB1"' + line + "/>";
        out += '<rect x="' + (x - 62) + '" y="149" width="124" height="32" rx="5" fill="#D9DADD"' + line + "/>";
        out += '<rect x="' + (x - 46) + '" y="154" width="92" height="22" rx="2" fill="#ffffff"' + line + "/>";
        word(x, 170, t.num(g.g, g.d) + " g", "lab", ' style="fill:#1a1a1a"');
        word(x, 201, "1 L " + (vi ? "" : "of ") + (vi ? g.vi : g.en));
      }
      side(105, GASES[0]);
      side(325, GASES[v.gas - 1]);
      word(220, 236, v.gas === 1 ? (vi ? "nặng bằng nhau" : "equally heavy") : vi ? "nặng gấp " + t.num(m.times, 1) + " lần hydrogen" : t.num(m.times, 1) + " times as heavy", "lab", ' font-size="16" style="fill:' + mix(MARK, 78) + '"');
      return out;
    },
  };
})());
