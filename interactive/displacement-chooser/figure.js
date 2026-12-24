/* S13, chapter 11: one halogen in water and one salt of a halogen, before and after. */
chbFigure("displacement-chooser", (function () {
  var W = 400, H = 230, SYM = ["Cl", "Br", "I"], WATER = ["#ECFCCB", "#FDBA74", "#B45309"], CLEAR = "#EFF6FF", BALL = ["#BBF7D0", "#FDBA74", "#D8B4FE"];
  var NAME = { en: ["chlorine water", "bromine water", "iodine water"], vi: ["nước chlorine", "nước bromine", "nước iodine"] };
  var SALT = { en: ["sodium chloride", "sodium bromide", "sodium iodide"], vi: ["sodium chloride", "sodium bromide", "sodium iodide"] };

  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function glass(x, colour) {
    return '<rect x="' + (x - 34) + '" y="62" width="68" height="46" fill="' + colour + '"/><path class="line" fill="none" d="M' + (x - 34) + " 40V108H" + (x + 34) + 'V40"/>';
  }
  function ball(x, y, k, charge) {
    return '<circle r="14" cx="' + x + '" cy="' + y + '" fill="' + BALL[k] + '" stroke="#404040"/>' + text("num", x, y + 4, SYM[k] + (charge ? "\u207B" : ""), "middle", ' style="fill:#1a1a1a"');
  }
  function pair(x, y, k) { return ball(x - 12, y, k) + ball(x + 12, y, k); }
  function ions(x, y, k) { return ball(x - 17, y, k, true) + ball(x + 17, y, k, true); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      if (!v.look) return { moved: 0, say: "foretell" };
      return { moved: v.x < v.salt ? 2 : 0, say: v.x < v.salt ? "change" : v.x === v.salt ? "same" : "nothing" };
    },
    draw: function (v, m, t) {
      var lang = t.lang === "vi" ? "vi" : "en", a = v.x - 1, b = v.salt - 1, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(text("lab", 60, 26, NAME[lang][a]), glass(60, WATER[a]), pair(60, 150, a));
      out.push(text("lab", 122, 88, "+"), text("lab", 184, 26, SALT[lang][b]), glass(184, CLEAR), ions(184, 150, b));
      out.push('<path class="axis" d="M236 86H262M256 81L262 86L256 91"/>');
      if (!v.look) out.push(text("lab", 325, 26, lang === "vi" ? "sau đó" : "afterwards"), '<path class="line" fill="none" d="M291 40V108H359V40"/>', text("lab", 325, 90, "?"));
      else {
        var free = Math.max(a, b), bound = Math.min(a, b);
        out.push(text("lab", 325, 26, lang === "vi" ? "sau đó" : "afterwards"), glass(325, WATER[free]), ions(325, 150, bound), pair(325, 184, free));
      }
      out.push(text("num", 122, 214, lang === "vi" ? "Ion sodium không được vẽ." : "The sodium ions are not drawn."));
      return out.join("");
    },
  };
})());
