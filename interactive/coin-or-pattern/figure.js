/* M1, chapter 11: a chain grows by one of three rules; see figure.yaml. */
chbFigure("coin-or-pattern", (function () {
  var W = 460, H = 220, UP = "#1D4ED8", DOWN = "#B45309", RED = "#BE123C", DARK = "#1F2328";
  var LOTS = [0.7, 0.44, 0.12, 0.02, 0.85, 0.21, 0.93, 0.65, 0.98, 0.8, 0.39, 0.09, 0.35, 0.69, 0.45, 0.66, 0.71, 0.25, 0.69, 0.93];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, extra) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function grow(v) {
    var s = "u", k, x, last;
    for (k = 0; k < v.step; k++) {
      x = LOTS[k]; last = s[s.length - 1];
      if (v.rule === 1) s += x < 0.5 ? "u" : "d";
      else if (v.rule === 2) s += x < 0.1 ? "d" : "u";
      else s += x < 0.1 ? (last === "u" ? "d" : "u") : last;
    }
    return s;
  }
  function tip(x, y, h) {
    var at = ' cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '"';
    if (h === "u") return "<circle" + at + ' r="7" ' + ink("fill", UP) + "/>";
    return "<circle" + at + ' r="6.2" fill="var(--paper, #fff)" stroke-width="1.8" ' + ink("stroke", DOWN) + "/><circle" + at + ' r="2" ' + ink("fill", DOWN) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = grow(v), k, m = 0;
      for (k = 1; k < s.length; k++) if (s[k] === s[k - 1]) m++;
      return { same: m, other: s.length - 1 - m, say: v.step === 0 ? "start" : ["coin", "site", "end"][v.rule - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s = grow(v), k, x = 20, gap = 21, y = 96, lot = LOTS[v.step - 1], bad = lot < 0.1, note;
      out += text(20, 24, (vi ? ["đồng xu quyết định", "tâm kim loại quyết định", "đầu mạch quyết định"] : ["a coin decides", "the site decides", "the end decides"])[v.rule - 1], "start");
      out += line(x - 8, y, x + gap * (s.length - 1) + 8, y, ' stroke-width="2.4" ' + ink("stroke", DARK));
      for (k = 0; k < s.length; k++) out += line(x + gap * k, y, x + gap * k, y + (s[k] === "u" ? -26 : 26), ' stroke-width="1.6" ' + ink("stroke", DARK)) + tip(x + gap * k, y + (s[k] === "u" ? -26 : 26), s[k]);
      for (k = 1; k < s.length; k++) out += text(x + gap * (k - 0.5), y + 60, s[k] === s[k - 1] ? "m" : "r", "middle", s[k] === s[k - 1] ? "" : ' font-weight="700" ' + ink("fill", RED));
      if (v.step) {
        if (v.rule === 1) note = lot < 0.5 ? (vi ? "dưới 0.5: phía trên" : "below 0.5: up") : (vi ? "từ 0.5 trở lên: phía dưới" : "0.5 or more: down");
        else if (v.rule === 2) note = bad ? (vi ? "dưới 0.1: một lỗi" : "below 0.1: an error") : (vi ? "không lỗi: phía trên" : "no error: up");
        else note = bad ? (vi ? "dưới 0.1: đổi phía" : "below 0.1: the side changes") : (vi ? "không lỗi: như nhóm trước" : "no error: like the one before");
        out += text(20, 198, (vi ? "số bốc được cuối cùng: " : "last lot: ") + t.num(lot, 2) + "; " + note.replace(/0\.(\d)/, function (z, d) { return t.num(+("0." + d), 1); }), "start");
      }
      return out;
    },
  };
})());
