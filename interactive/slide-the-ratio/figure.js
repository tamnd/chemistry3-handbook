/* B1, chapter 14: what ATP pays against the ratio of ATP to ADP; see figure.yaml. */
chbFigure("slide-the-ratio", (function () {
  var W = 460, H = 420, X0 = 58, X1 = 440, Y0 = 350, Y1 = 40, LOW = -10, HIGH = 70, RT = 8.314 * 310.15 / 1000;
  var WORDS = {
    en: ["what ATP pays, kJ/mol", "value of the table: 30.5", "in cells", "ATP for one ADP"],
    vi: ["ATP trả được, kJ/mol", "giá trị trong bảng: 30,5", "trong tế bào", "số ATP trên một ADP"]
  };
  function pays(power, phosphate) { return 30.5 + RT * (power * Math.LN10 - Math.log(phosphate / 1000)); }
  function across(p) { return X0 + (X1 - X0) * (p + 7) / 10; }
  function up(q) { return Y0 - (Y0 - Y1) * (q - LOW) / (HIGH - LOW); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = pays(v.power, v.phosphate), say;
      if (Math.abs(q) < 1) say = "rest";
      else say = q < 0 ? "below" : q < 30.5 ? "poor" : q < 45 ? "more" : "cell";
      return { pays: q, away: q / (RT * Math.LN10), say: say };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = across(v.power), y = up(m.pays);
      function text(a, b, s, anchor, more) { svg += '<text class="lab" x="' + t.f2(a) + '" y="' + t.f2(b) + '" text-anchor="' + anchor + '" style="font-size:16px' + (more || "") + '">' + s + "</text>"; }
      svg += '<rect x="' + X0 + '" y="' + t.f2(up(65)) + '" width="' + (X1 - X0) + '" height="' + t.f2(up(45) - up(65)) + '" fill="#CCFBF1"/>';
      text(X0 + 10, up(55) + 5, words[2], "start", ";fill:#0F6868");
      [0, 20, 40, 60].forEach(function (q) {
        svg += '<line x1="' + X0 + '" y1="' + t.f2(up(q)) + '" x2="' + X1 + '" y2="' + t.f2(up(q)) + '" stroke="' + (q ? "#D1D5DB" : "#374151") + '" stroke-width="' + (q ? 1 : 1.6) + '"/>';
        text(X0 - 8, up(q) + 5, String(q), "end");
      });
      svg += '<line x1="' + X0 + '" y1="' + t.f2(up(30.5)) + '" x2="' + X1 + '" y2="' + t.f2(up(30.5)) + '" stroke="#6B7280" stroke-width="1.8" stroke-dasharray="5 4"/>';
      text(X0 + 10, up(30.5) - 8, words[1], "start", ";fill:#4B5563");
      [[-6, "10⁻⁶"], [-4, "10⁻⁴"], [-2, "10⁻²"], [0, "1"], [2, "100"]].forEach(function (k) {
        svg += '<line x1="' + t.f2(across(k[0])) + '" y1="' + Y0 + '" x2="' + t.f2(across(k[0])) + '" y2="' + (Y0 + 6) + '" stroke="#374151" stroke-width="1.5"/>';
        text(across(k[0]), Y0 + 24, k[1], "middle");
      });
      svg += '<path d="M' + X0 + " " + Y1 + " L" + X0 + " " + Y0 + " L" + X1 + " " + Y0 + '" fill="none" stroke="#374151" stroke-width="1.6"/>';
      text(14, 24, words[0], "start");
      text((X0 + X1) / 2, Y0 + 52, words[3], "middle");
      svg += '<line x1="' + t.f2(across(-7)) + '" y1="' + t.f2(up(pays(-7, v.phosphate))) + '" x2="' + t.f2(across(3)) + '" y2="' + t.f2(up(pays(3, v.phosphate))) + '" stroke="#0F6868" stroke-width="3"/>';
      svg += '<line x1="' + t.f2(x) + '" y1="' + t.f2(up(0)) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '" stroke="#BE123C" stroke-width="5"/>';
      svg += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="8" fill="#BE123C"/>';
      text(v.power < -5.5 ? x + 14 : x > 400 ? x - 14 : x + 14, v.power < -5.5 ? up(0) - 24 : y + 24, t.num(m.pays, 1), x > 400 ? "end" : "start", ";fill:#BE123C;font-weight:bold");
      return svg;
    }
  };
})());
