/* F4, chapter 13: a cut in the name of a medicine, and the stem behind it. The stems of figs/F4/_f4_world.py. */
chbFigure("stem-reader", (function () {
  var W = 420, H = 150;
  var WORDS = ["atenolol", "captopril", "losartan", "simvastatin", "omeprazole", "amoxicillin", "aciclovir", "procaine", "paracetamol"];
  var STEMS = [4, 4, 6, 8, 7, 6, 3, 5, 0];           // how many letters the stem has

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.medicine) - 1, n = Math.round(v.letters), s = STEMS[k];
      return { letters_left: WORDS[k].length - n, say: s === 0 ? "none" : n < s ? "short" : n > s ? "long" : "s" + (k + 1) };
    },
    draw: function (v, m, t) {
      var k = Math.round(v.medicine) - 1, n = Math.round(v.letters), word = WORDS[k], good = m.say.charAt(0) === "s" && m.say !== "short";
      var w = 31, x0 = (W - w * word.length) / 2, cut = x0 + w * (word.length - n);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + 'px" text-anchor="middle">' + s + "</text>");
      }
      if (good) out.push('<rect class="fill-soft" x="' + t.f2(cut) + '" y="38" width="' + t.f2(w * n) + '" height="42" rx="5"/>');
      word.split("").forEach(function (letter, i) { text(x0 + w * (i + 0.5), 67, letter, 25); });
      out.push('<path class="' + (good ? "path a" : "path") + '" fill="none" d="M' + t.f2(cut) + " 28 L" + t.f2(cut) + ' 90"/>');
      text((cut + x0 + w * word.length) / 2, 118, "-" + word.slice(word.length - n), 17);
      return out.join("");
    },
  };
})());
