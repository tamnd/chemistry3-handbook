/* F2, chapter 3: one greasy flask and five measures. A person is orange who has to do something right; each dot in the air is 5 mL of solvent. */
chbFigure("ladder-of-controls", (function () {
  var W = 440, H = 300, WARM = "#B3471B", GOOD = "#3E7D4F", STEEL = "#5F6B78", AIR = "#3B78A8", ACT = [0, 1, 1, 10, 10], ML = [0, 10, 0, 100, 100];
  var EN = ["leave it out", "another, or less", "close it in", "make a rule", "wear something"], VI = ["bỏ hẳn", "đổi, hoặc ít đi", "nhốt lại", "đặt quy định", "mang đồ bảo hộ"];

  function person(x, y, busy, goggles) {
    var c = busy ? WARM : STEEL;
    return '<circle cx="' + x + '" cy="' + (y - 34) + '" r="8" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '" stroke-width="1.6"/>'
      + '<path d="M' + (x - 10) + " " + y + "V" + (y - 17) + "Q" + x + " " + (y - 29) + " " + (x + 10) + " " + (y - 17) + "V" + y + 'Z" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '" stroke-width="1.6"/>'
      + (goggles ? '<rect x="' + (x - 9) + '" y="' + (y - 39) + '" width="18" height="6" rx="2" fill="#fff" stroke="' + GOOD + '" stroke-width="2"/>' : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { act: ACT[v.step - 1], air: ML[v.step - 1], say: "s" + v.step }; },
    draw: function (v, m, t) {
      var names = t.lang === "vi" ? VI : EN, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x;
      /* the ladder */
      for (k = 0; k < 5; k++) {
        y = 24 + 50 * k;
        out.push('<rect x="8" y="' + y + '" width="128" height="40" rx="4" fill="' + GOOD + '" fill-opacity="' + (k + 1 === v.step ? 0.5 : 0.1) + '" stroke="' + GOOD + '" stroke-width="' + (k + 1 === v.step ? 2.4 : 0.8) + '"/>');
        out.push('<text class="lab" x="72" y="' + (y + 25) + '" text-anchor="middle">' + names[k] + "</text>");
      }
      /* the bench and the flask */
      out.push('<rect x="160" y="170" width="150" height="8" fill="#A6ABB3" stroke="#1a1a1a"/><path d="M172 178V272M298 178V272" stroke="#1a1a1a" stroke-width="2"/>');
      if (v.step === 3) {
        out.push('<rect x="184" y="62" width="106" height="108" fill="#EAF1F7"/><path d="M184 170V62H232V36M252 36V62H290V170" fill="none" stroke="#1a1a1a" stroke-width="2.2"/><rect x="186" y="66" width="5" height="62" fill="' + AIR + '"/>');
        out.push('<path d="M242 100V30" stroke="' + WARM + '" stroke-width="2.4" fill="none"/><path d="M242 20l-6 13h12z" fill="' + WARM + '"/>');
      }
      out.push('<path d="M216 170L232 138V122H244V138L260 170Z" fill="' + (v.step === 1 ? "#A3BED5" : "#D9A38D") + '" stroke="#1a1a1a" stroke-width="1.8"/>');
      if (v.step === 1) out.push('<circle cx="230" cy="150" r="5" fill="#fff" stroke="#1a1a1a"/><circle cx="242" cy="146" r="6" fill="#fff" stroke="#1a1a1a"/><circle cx="238" cy="157" r="4" fill="#fff" stroke="#1a1a1a"/><path d="M276 168V118M268 162H284M268 156H284M268 150H284M268 144H284" stroke="' + STEEL + '" stroke-width="2.4"/>');
      if (v.step === 4) out.push('<g transform="translate(99 0)"><rect x="262" y="24" width="38" height="38" rx="4" fill="#fff" stroke="' + WARM + '" stroke-width="2.4"/><path d="M272 54Q270 44 277 42Q280 38 279 30Q288 38 289 46Q290 54 284 56H276Z" fill="' + WARM + '" fill-opacity="0.45"/><path d="M265 59L297 27" stroke="' + WARM + '" stroke-width="2.4"/></g>');
      /* the vapour: a dot is 5 mL */
      for (k = 1; k <= m.air / 5; k++) {
        x = 160 + 150 * ((0.5 + 0.7549 * k) % 1); y = 22 + 92 * ((0.5 + 0.5698 * k) % 1);
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="3.6" fill="' + WARM + '"/>');
      }
      /* ten people in two rows; the first one is at the flask */
      for (k = 0; k < 10; k++) out.push(person(336 + 22 * (k % 5), k < 5 ? 130 : 220, k < m.act, v.step === 5));
      return out.join("");
    },
  };
})());
