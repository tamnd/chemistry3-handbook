/* S14, chapter 12: a hidden solid and four questions. Each answer keeps the structures that fit it. The rules are in figure.yaml, and
   the answers are from data/S14/thirty-substances. The still twin is figs/S14/s14-12-path-of-questions.py. */
chbFigure("ask-the-unknown", (function () {
  var W = 440, H = 262, KINDS = ["mol", "ion", "met", "net"], INK = { mol: "#1D4ED8", ion: "#B45309", met: "#0D9488", net: "#4B5563" };
  var KEEP = [
    { yes: "met net", no: "mol ion net" },
    { yes: "mol met", no: "ion met net" },
    { yes: "mol ion", no: "mol ion met net" },
    { yes: "ion met", no: "mol net" }
  ];
  var LIST = [                                        // dry current, gone below 300, in water, melt conducts
    { en: "sugar", vi: "đường", is: "mol", a: ["no", "yes", "yes", "?"] },
    { en: "table salt", vi: "muối ăn", is: "ion", a: ["no", "no", "yes", "yes"] },
    { en: "quartz", vi: "thạch anh", is: "net", a: ["no", "no", "no", "?"] },
    { en: "mercury", vi: "thuỷ ngân", is: "met", a: ["yes", "yes", "no", "yes"] },
    { en: "iodine", vi: "iodine", is: "mol", a: ["no", "yes", "no", "no"] },
    { en: "silver chloride", vi: "bạc chloride", is: "ion", a: ["no", "no", "no", "yes"] },
    { en: "tungsten", vi: "wolfram", is: "met", a: ["yes", "no", "no", "yes"] },
    { en: "graphite", vi: "than chì", is: "net", a: ["yes", "no", "no", "?"] }
  ];
  var ASK = {
    en: ["Does the dry solid conduct?", "Melted or gone below 300 °C?", "Does it dissolve in water?", "Does the melt conduct?"],
    vi: ["Chất rắn khô có dẫn điện không?", "Dưới 300 °C đã chảy hoặc bay hơi chưa?", "Có tan trong nước không?", "Khi nóng chảy có dẫn điện không?"]
  };
  var WORD = { en: { yes: "yes", no: "no", "?": "not known", mol: "molecules", ion: "ions", met: "metal", net: "giant" },
               vi: { yes: "có", no: "không", "?": "không rõ", mol: "phân tử", ion: "ion", met: "kim loại", net: "mạng" } };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = LIST[v.n - 1], asked = [v.a, v.b, v.c, v.d], left = KINDS.slice(), count = 0;
      asked.forEach(function (on, i) {
        if (!on) return;
        count += 1;
        var keep = KEEP[i][one.a[i]];
        if (keep) left = left.filter(function (k) { return keep.split(" ").indexOf(k) >= 0; });
      });
      return { one: one, asked: asked, kinds: left, count: count, left: left.length,
        say: count === 0 ? "start" : left.length === 1 ? (count === 2 ? "two" : "one") : count === 4 ? "stuck" : "more" };
    },
    draw: function (v, m, t) {
      var L = t.lang === "vi" ? "vi" : "en", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      ASK[L].forEach(function (q, i) {
        var y = 16 + 34 * i, on = m.asked[i];
        out.push('<rect class="' + (on ? "axis" : "grid") + '" fill="none" x="14" y="' + y + '" width="' + (W - 28) + '" height="28" rx="4"/>');
        out.push('<text class="lab" x="24" y="' + (y + 19) + '"' + (on ? "" : ' opacity="0.65"') + ">" + (i + 1) + ". " + q + "</text>");
        out.push('<text class="lab" x="' + (W - 24) + '" y="' + (y + 19) + '" text-anchor="end">' + (on ? WORD[L][m.one.a[i]] : "...") + "</text>");
      });
      KINDS.forEach(function (k, i) {
        var x = 14 + 104 * i, on = m.kinds.indexOf(k) >= 0, hex = INK[k];
        out.push('<rect x="' + x + '" y="166" width="100" height="42" rx="5" stroke="' + hex + '" fill="' + hex + '" fill-opacity="' + (on ? 0.2 : 0) + '" stroke-width="' + (on ? 2 : 0.8) + '" stroke-opacity="' + (on ? 1 : 0.35) + '"/>');
        out.push('<text class="lab" x="' + (x + 50) + '" y="192" text-anchor="middle"' + (on ? "" : ' opacity="0.4" text-decoration="line-through"') + ">" + WORD[L][k] + "</text>");
      });
      out.push('<text class="lab" x="' + W / 2 + '" y="240" text-anchor="middle">' + (v.show ? m.one[L] + ": " + WORD[L][m.one.is] : "?") + "</text>");
      return out.join("");
    },
  };
})());
