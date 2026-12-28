/* E3, chapter 14: an invented town with 1000 people who drink coffee and 1000 who do not. Of the others 10 in 100 smoke. A smoker
   gets ill with the chance 10 in 100 and anybody else with 1 in 100; coffee multiplies both chances by one factor. */
chbFigure("slide-the-smokers", (function () {
  var W = 400, H = 230, BASE = 168, TALL = 128, COFFEE = "#8A5A2B", NONE = "#B9A48C", BAD = "#B3123A";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function count(v) {
    var s = v.smokers / 100, sick = 1000 * s * 0.1 * v.factor, rest = 1000 * (1 - s) * 0.01 * v.factor;
    return { sick: sick, rest: rest, all: sick + rest };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = count(v), ratio = a.all / 19, none = Math.abs(v.factor - 1) < 0.001, say;
      if (none) say = ratio > 1.05 ? "blamed" : ratio < 0.95 ? "praised" : "equal";
      else if ((v.factor > 1) !== (ratio > 1)) say = "turned";
      else say = "wrong";
      if (!none && v.smokers === 10) say = "right";
      return { ill: a.all, ratio: ratio, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = count(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function bar(x, share, hex) {
        var h = TALL * share / 20;
        out.push('<rect x="' + x + '" y="' + (BASE - h).toFixed(1) + '" width="34" height="' + h.toFixed(1) + '" style="' + ink("fill", hex) + '"/>');
        out.push('<text class="lab" x="' + (x + 17) + '" y="' + (BASE - h - 5).toFixed(1) + '" text-anchor="middle">' + t.num(share, 1) + "%</text>");
      }
      function words(x, y, s, anchor, style) {
        out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (style ? ' style="' + style + '"' : "") + ">" + s + "</text>");
      }
      bar(24, a.all / 10, COFFEE);
      bar(74, 1.9, NONE);
      bar(172, 10 * v.factor, COFFEE);
      bar(222, 10, NONE);
      bar(296, v.factor, COFFEE);
      bar(346, 1, NONE);
      out.push('<line class="axis" x1="12" x2="120" y1="' + BASE + '" y2="' + BASE + '"/>');
      out.push('<line class="axis" x1="160" x2="390" y1="' + BASE + '" y2="' + BASE + '"/>');
      out.push('<line x1="140" x2="140" y1="22" y2="190" stroke-width="1" stroke-dasharray="4 4" style="' + ink("stroke", "#777777") + '"/>');
      words(66, 186, vi ? "tất cả" : "all together");
      words(214, 186, vi ? "người hút thuốc" : "smokers");
      words(338, 186, vi ? "người không hút" : "others");
      out.push('<rect x="60" y="204" width="13" height="13" style="' + ink("fill", COFFEE) + '"/>');
      words(79, 215, vi ? "có uống cà phê" : "with coffee", "start");
      out.push('<rect x="220" y="204" width="13" height="13" style="' + ink("fill", NONE) + '"/>');
      words(239, 215, vi ? "không uống" : "without coffee", "start");
      words(12, 14, vi ? "tỉ lệ bị bệnh" : "share who are ill", "start", ink("fill", BAD));
      return out.join("");
    },
  };
})());
