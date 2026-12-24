/* S13, chapter 11: fluorine, chlorine, bromine and iodine at one temperature. */
chbFigure("temperature-and-state", (function () {
  var W = 400, H = 220, SET = [
    { en: "fluorine", vi: "fluorine", m: -219.7, b: -188.2, gas: "#FEF9C3", full: "#FDE68A" },
    { en: "chlorine", vi: "chlorine", m: -101.0, b: -34.05, gas: "#D9F99D", full: "#BEF264" },
    { en: "bromine", vi: "bromine", m: -7.25, b: 59.35, gas: "#FDBA74", full: "#9A3412" },
    { en: "iodine", vi: "iodine", m: 113.65, b: 184.55, gas: "#D8B4FE", full: "#4B5563" }];
  var WORD = { en: ["solid", "liquid", "gas"], vi: ["rắn", "lỏng", "khí"] };
  var DOTS = [[-22, 18], [4, 34], [22, 12], [-10, 56], [18, 62], [-24, 80], [8, 84]], LUMPS = [[-28, 0], [-8, 0], [12, 0], [-18, 15], [2, 15]];

  function state(s, t) { return t < s.m ? 0 : t < s.b ? 1 : 2; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function jar(x, s, how) {
    var out = [], foot = 170;
    out.push('<rect x="' + (x - 34) + '" y="68" width="68" height="102" rx="4" fill="' + (how === 2 ? s.gas : "#ffffff") + '"/>');
    if (how === 1) out.push('<rect x="' + (x - 33) + '" y="134" width="66" height="35" fill="' + s.full + '"/>');
    if (how === 0) LUMPS.forEach(function (p) {
      out.push('<path fill="' + s.full + '" stroke="#404040" stroke-width="0.7" d="M' + (x + p[0]) + " " + (foot - 2 - p[1]) + "l2 -13l13 -1l3 14Z" + '"/>');
    });
    if (how === 2) DOTS.forEach(function (p) { out.push('<circle r="2" fill="#404040" cx="' + (x + p[0]) + '" cy="' + (foot - p[1]) + '"/>'); });
    out.push('<rect class="line" fill="none" x="' + (x - 34) + '" y="68" width="68" height="102" rx="4"/>', '<rect x="' + (x - 20) + '" y="58" width="40" height="10" fill="#9CA3AF"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = [0, 0, 0];
      SET.forEach(function (s) { n[state(s, v.t)] += 1; });
      return { solid: n[0], liquid: n[1], gas: n[2],
        say: n[2] === 0 ? "frozen" : n[2] === 4 ? "hot" : v.t >= SET[2].b ? "warm" : v.t >= SET[2].m ? "room" : n[1] === 1 && n[2] === 1 ? "three" : "cold" };
    },
    draw: function (v, m, t) {
      var lang = t.lang === "vi" ? "vi" : "en", y = 170 - 110 * (v.t + 250) / 450, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect class="line" fill="none" x="26" y="50" width="12" height="122" rx="6"/>', '<circle class="fill-ink" cx="32" cy="178" r="11"/>');
      out.push('<rect class="fill-ink" x="30" y="' + t.f2(y) + '" width="4" height="' + t.f2(178 - y) + '"/>', text("num", 32, 40, t.num(v.t, 0) + " °C"));
      SET.forEach(function (s, i) {
        var x = 104 + 82 * i, how = state(s, v.t);
        out.push(jar(x, s, how), text("lab", x, 188, s[lang]), text("num", x, 204, WORD[lang][how]));
      });
      return out.join("");
    },
  };
})());
