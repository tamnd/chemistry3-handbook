/* S15, chapter 4: four masses as bars. The slider sets the number for half a molecule of hydrogen, and all the others follow; see figure.yaml. */
chbFigure("hydrogen-is-one", (function () {
  var W = 440, H = 250, MARK = "#0F6868", ROWS = [
    { en: ["half a molecule", "of hydrogen"], vi: ["nửa phân tử", "hydrogen"], n: 1, c: "#DDE2EA" },
    { en: ["one atom", "of carbon"], vi: ["một nguyên tử", "carbon"], n: 12, c: "#C9CBD0" },
    { en: ["one atom", "of oxygen"], vi: ["một nguyên tử", "oxygen"], n: 16, c: "#EFC9C6" },
    { en: ["one molecule", "of water"], vi: ["một phân tử", "nước"], n: 18, c: "#BBD8E8" },
  ];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { oxygen: 16 * v.unit, ratio: 16 * v.unit / v.unit, say: v.unit === 1 ? "his" : v.unit > 1 ? "larger" : "smaller" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x0 = 130, k = 7.1, i, y, x, r;
      function word(x, y, words, cls, more) { out += '<text class="' + (cls || "lab") + '" x="' + t.f2(x) + '" y="' + y + '"' + (more || "") + ">" + words + "</text>"; }
      for (i = 0; i <= 36; i += 6) {
        x = x0 + k * i;
        out += '<line class="tick" x1="' + t.f2(x) + '" y1="196" x2="' + t.f2(x) + '" y2="202"/>';
        word(x, 215, String(i), "num", ' text-anchor="middle"');
      }
      out += '<line class="line" x1="' + x0 + '" y1="196" x2="' + t.f2(x0 + k * 38) + '" y2="196"/>';
      for (i = 0; i < 4; i++) {
        r = ROWS[i]; y = 10 + 46 * i;
        out += '<rect x="' + x0 + '" y="' + (y + 4) + '" width="' + t.f2(k * r.n * v.unit) + '" height="26" rx="2" fill="' + r.c + '" style="stroke:var(--ink, #1a1a1a)" stroke-width="1.2"/>';
        word(x0 - 8, y + 14, (vi ? r.vi : r.en)[0], "lab", ' text-anchor="end"');
        word(x0 - 8, y + 30, (vi ? r.vi : r.en)[1], "lab", ' text-anchor="end"');
        word(x0 + k * r.n * v.unit + 7, y + 22, t.num(r.n * v.unit, (r.n * v.unit) % 1 ? ((r.n * v.unit * 2) % 1 ? 2 : 1) : 0));
      }
      word(W / 2, 240, (vi ? "oxygen chia cho hydrogen: " : "oxygen divided by hydrogen: ") + t.num(m.oxygen, 0) + " / " + t.num(v.unit, v.unit % 1 ? (v.unit * 2 % 1 ? 2 : 1) : 0) + " = 16", "lab",
        ' text-anchor="middle" style="fill:' + mix(MARK, 78) + '"');
      return out;
    },
  };
})());
