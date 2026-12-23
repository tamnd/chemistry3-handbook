/* S15, chapter 2: an amount of one of four things. The number stays when the thing changes; the mass and the size do not; see figure.yaml. */
chbFigure("pick-your-pile", (function () {
  var W = 440, H = 250, NA = 6.02214076, UP = "⁰¹²³⁴⁵⁶⁷⁸⁹", MARK = "#0F6868";
  /* mass of one mole in grams, and the size: a ball (km, of matter with 1 g/cm3), a stack (km), a volume (cm3) */
  var THINGS = [
    { en: "eggs", vi: "quả trứng", g: 60 * NA * 1e23 },
    { en: "sheets of paper", vi: "tờ giấy", g: 5 * NA * 1e23 },
    { en: "atoms of iron", vi: "nguyên tử sắt", g: 55.845 },
    { en: "molecules of water", vi: "phân tử nước", g: 18.02 },
  ];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function power(x, t) {
    var e = Math.floor(Math.log10(x)), m = x / Math.pow(10, e);
    if (m >= 9.95) { m /= 10; e += 1; }
    return t.num(m, 1) + " × 10" + String(e).split("").map(function (d) { return UP[+d]; }).join("");
  }

  function thousands(hundreds, vi) { return Math.floor(hundreds / 10) + (vi ? "." : ",") + hundreds % 10 + "00"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { count: NA * v.n, say: v.n !== 1 ? "other" : ["egg", "sheet", "iron", "water"][v.thing - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", it = THINGS[v.thing - 1], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, s;
      var g = it.g * v.n, line = ' stroke="#1a1a1a" stroke-width="1.2"', size;
      function word(x, y, words, cls, more) { out += '<text class="' + (cls || "lab") + '" x="' + x + '" y="' + y + '"' + (more || "") + ">" + words + "</text>"; }
      var teal = ' style="fill:' + mix(MARK, 78) + '"';

      if (v.thing === 1) {
        out += '<ellipse cx="85" cy="92" rx="30" ry="39" fill="#E8D0C0"' + line + "/>";
        size = (vi ? "một quả cầu rộng " : "a ball ") + thousands(Math.round(Math.cbrt(6 * g / Math.PI) / 1e5 / 100), vi) + " km" + (vi ? "" : " wide");
      } else if (v.thing === 2) {
        for (i = 0; i < 6; i++) out += '<path d="M40 ' + (112 - 5 * i) + "h70l22 -24h-70z" + '" fill="#F4F5F7"' + line + "/>";
        size = (vi ? "một chồng cao " : "a stack ") + power(NA * v.n * 1e23 * 1e-7, t) + " km" + (vi ? "" : " high");
      } else if (v.thing === 3) {
        s = 62 * Math.cbrt(v.n);
        out += '<rect x="' + t.f2(85 - s / 2) + '" y="' + t.f2(130 - s) + '" width="' + t.f2(s) + '" height="' + t.f2(s) + '" rx="3" fill="#AAB2C0"' + line + "/>";
        size = (vi ? "một khối " : "a block of ") + t.num(g / 7.87, 1) + " cm³";
      } else {
        k = 28 * v.n;
        out += '<path d="M' + t.f2(62 - 0.1 * k) + " " + (130 - k) + "L62 130H108L" + t.f2(108 + 0.1 * k) + " " + (130 - k) + 'Z" fill="#AECFE2"/>';
        out += '<path d="M53.5 45L62 130H108L116.5 45" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2"/>';
        size = t.num(g, 0) + " mL";
      }
      word(85, 160, vi ? it.vi : it.en, "lab", ' text-anchor="middle"');

      word(190, 40, t.num(v.n, 2) + " mol", "lab", ' font-size="17"');
      word(190, 76, (vi ? "số: " : "number: ") + t.num(m.count, 2) + " × 10²³", "lab", teal);
      word(190, 106, (vi ? "khối lượng: " : "mass: ") + (g > 1e6 ? power(g / 1000, t) + " kg" : t.num(g, 1) + " g"));
      word(190, 136, (vi ? "kích thước: " : "size: ") + size);

      word(20, 190, vi ? "số đồ vật" : "number of things");
      out += '<rect x="20" y="200" width="' + t.f2(200 * v.n) + '" height="22" rx="3" fill="#B7D0D0" style="stroke:' + mix(MARK, 78) + '" stroke-width="1.4"/>';
      for (i = 0; i <= 2; i++) {
        out += '<line class="tick" x1="' + (20 + 200 * i) + '" y1="224" x2="' + (20 + 200 * i) + '" y2="230"/>';
        word(20 + 200 * i, 243, i + " mol", "num", ' text-anchor="' + (i ? (i === 2 ? "end" : "middle") : "start") + '"');
      }
      return out;
    },
  };
})());
