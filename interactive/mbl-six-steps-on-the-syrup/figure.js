/* T1, chapter 3: six steps from an empty sheet to a checked answer, for juice that is boiled down to syrup; see figure.yaml. */
chbFigure("mbl-six-steps-on-the-syrup", (function () {
  var W = 480, H = 270, LINE = "#D9480F", GREEN = "#15803D", BLUE = "#1F6FB8";
  var JUICE = 1000, IN = 0.15, OUT = 0.65, SYRUP = JUICE * IN / OUT, STEAM = JUICE - SYRUP;
  var NAMES = [["1 Draw", "1 Vẽ"], ["2 Line", "2 Khoanh"], ["3 Basis", "3 Cơ sở"], ["4 Known", "4 Đã biết"], ["5 Count", "5 Đếm"], ["6 Solve", "6 Giải"]];
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function arrow(x1, y1, x2, y2) {
    var dx = Math.sign(x2 - x1), dy = Math.sign(y2 - y1);
    return '<path class="axis" style="stroke-width:1.8" d="M' + x1 + " " + y1 + "L" + x2 + " " + y2 + "M" + (x2 - 7 * dx - 4 * dy) + " " + (y2 - 7 * dy - 4 * dx) + "L" + x2 + " " + y2 + "L" + (x2 - 7 * dx + 4 * dy) + " " + (y2 - 7 * dy + 4 * dx) + '"/>';
  }
  function number(x, y, n) { return '<path class="bg" d="M' + x + " " + (y - 10) + 'l10 10l-10 10l-10 -10z"/><path class="axis" d="M' + x + " " + (y - 10) + 'l10 10l-10 10l-10 -10z"/>' + text(x, y + 4, n); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.round(v.step);
      return { known: s < 3 ? 0 : s === 3 ? 1 : s < 6 ? 3 : 5, letters: s === 4 || s === 5 ? 2 : 0, say: "s" + s };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.step), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function n(x) { return vi ? x.toFixed(1).replace(".", ",") : x.toFixed(1); }
      var pc = vi ? "% đường" : " percent sugar";
      NAMES.forEach(function (a, k) {
        var x = 6 + 78.5 * k;
        out += '<rect class="axis" x="' + x + '" y="6" width="74" height="22" rx="4" style="' + (k + 1 === s ? "stroke-width:2.4" : k + 1 < s ? "" : "stroke-opacity:0.35") + '"/>' + text(x + 37, 21, a[vi ? 1 : 0], "middle", k + 1 > s ? ";fill-opacity:0.5" : k + 1 === s ? ";font-weight:bold" : "");
      });
      out += arrow(90, 160, 196, 160) + arrow(284, 160, 396, 160) + arrow(240, 138, 240, 74);
      out += '<rect class="axis" x="196" y="138" width="88" height="44" style="stroke-width:1.6"/>' + text(240, 164, vi ? "cô đặc" : "evaporator");
      out += number(122, 160, "1") + number(346, 160, "2") + number(240, 93, "3");
      out += text(84, 164, vi ? "nước mía" : "juice", "end") + text(402, 164, vi ? "si-rô" : "syrup", "start") + text(256, 80, vi ? "hơi nước" : "steam", "start");
      if (s >= 2) out += '<rect x="178" y="118" width="124" height="80" rx="10" fill="none" stroke="' + LINE + '" stroke-width="2.4" stroke-dasharray="2 4"/>';
      if (s >= 3) out += '<rect x="8" y="42" width="152" height="24" rx="4" fill="none" stroke="' + BLUE + '" stroke-width="1.6"/>' + text(84, 58, vi ? "cơ sở: 1000 kg nước mía" : "basis: 1000 kg of juice");
      if (s >= 4) {
        out += text(122, 142, "1000 kg") + text(112, 188, n(100 * IN) + pc) + text(366, 188, n(100 * OUT) + pc) + text(256, 111, vi ? "chỉ có nước" : "only water", "start");
        out += text(350, 142, s === 6 ? n(SYRUP) + " kg" : "m2 = ?", "middle", ";font-weight:bold") + text(256, 95, s === 6 ? n(STEAM) + " kg" : "m3 = ?", "start", ";font-weight:bold");
      }
      if (s === 5) out += text(240, 226, vi ? "thiếu: m2, m3   →   2" : "missing: m2, m3   →   2") + text(240, 244, vi ? "cân bằng: đường, nước   →   2" : "balances: sugar, water   →   2") + text(240, 262, "2 − 2 = 0", "middle", ";font-weight:bold");
      if (s === 6) {
        out += text(240, 218, (vi ? "đường: 150 kg / 0,65 = " : "sugar: 150 kg / 0.65 = ") + n(SYRUP) + " kg") + text(240, 235, (vi ? "tất cả: 1000 kg − " : "all: 1000 kg − ") + n(SYRUP) + " kg = " + n(STEAM) + " kg");
        out += text(228, 258, (vi ? "nước: vào " : "water: in ") + n(JUICE * (1 - IN)) + " kg, " + (vi ? "ra " : "out ") + n(SYRUP * (1 - OUT) + STEAM) + " kg", "middle", ";font-weight:bold") + '<path d="M352 252l5 6l10 -13" fill="none" stroke="' + GREEN + '" stroke-width="2.6"/>';
      }
      return out;
    },
  };
})());
