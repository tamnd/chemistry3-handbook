/* P3, chapter 2: the falls of the lead in the machine of Joule, and the water in the pot; see figure.yaml. The colours are those of
   figs/P3/p3-02-paddle-in-water.py. */
chbFigure("paddle-in-water", (function () {
  var W = 400, H = 240, LEAD = 26.32, G = 9.81, FALL = 1.6, WATER = 6316, C = 4.186;
  var WORK = "#1D4ED8", HOT = "#BE123C", BLUE = "#2F7FB5", GREY = "#64748B";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + hex + '" fill-opacity="' + o + '"/>'; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = v.falls * LEAD * G * FALL, k = w / (WATER * C);
      return { deep: v.falls * FALL, work: w, rise: k, say: v.falls === 0 ? "none" : k < 0.05 ? "few" : v.falls === 20 ? "joule" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], top = 30, low = 196, h, a = v.falls % 2 ? 0.55 : 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // The pot with its paddle.
      out.push(rect(96, 124, 96, 72, BLUE, 0.25 + 0.25 * m.rise / 0.63), '<path fill="none" stroke-width="2" ' + ink("stroke", GREY) + ' d="M96 108V196H192V108"/>');
      out.push('<line stroke-width="3" ' + ink("stroke", GREY) + ' x1="144" y1="38" x2="144" y2="186"/>');
      [146, 172].forEach(function (y) { out.push(rect(144 - 34 * a, y - 6, 68 * a, 12, "#A16207", 0.75)); });
      // The lead has come down, and the crank brings it up for the next fall.
      out.push(line("axis", 18, 196, 76, 196), '<path fill="none" stroke-width="1.4" ' + ink("stroke", GREY) + ' d="M144 46H46V' + (v.falls ? 162 : 60) + '"/>');
      out.push(rect(22, v.falls ? 162 : 60, 48, 32, GREY, 0.85), text("num", 46, 214, "26.3 kg"));
      out.push(text("lab", 144, 214, vi ? "6,3 kg nước" : "6.3 kg of water"));
      // Two bars: the lead and the water.
      h = (low - top - 14) * m.work / 16526;
      out.push(line("axis", 222, low, 388, low));
      if (h > 0) out.push(rect(238, low - h, 50, h, WORK, 0.7), rect(320, low - h, 50, h, HOT, 0.7));
      out.push(text("num", 263, low - h - 6, Math.round(m.work) + " J"), text("num", 345, low - h - 6, "+" + m.rise.toFixed(3) + " K"));
      out.push(text("lab", 263, 214, vi ? "chì mất" : "lead: lost"), text("lab", 345, 214, vi ? "nước nhận" : "water: gained"));
      return decimals(out.join(""), t);
    }
  };
})());
