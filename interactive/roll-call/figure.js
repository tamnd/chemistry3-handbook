/* F6, chapter 11: the roll call from 13 to 79. The place that is called has a ring, and below it stand the line that the rule
   foretells and the line of the table of 1914, if there is one. The still picture is f6-11-three-places-empty. */
chbFigure("roll-call", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", CELL = 30, X0 = 15, Y0 = 8, SX = 20, SW = 500;
  // the strongest line of each place in the tables of 1914, in angstrom: K up to silver, L after it
  var LINES = { 13: 8.364, 14: 7.142, 17: 4.750, 19: 3.759, 20: 3.368, 22: 2.758, 23: 2.519, 24: 2.301, 25: 2.111, 26: 1.946, 27: 1.798, 28: 1.662,
    29: 1.549, 30: 1.445, 39: 0.838, 40: 0.794, 41: 0.750, 42: 0.721, 44: 0.638, 45: 0, 46: 0.584, 47: 0.560, 50: 3.619, 51: 3.458, 57: 2.676, 58: 2.567,
    59: 2.471, 60: 2.382, 62: 2.208, 63: 2.130, 64: 2.057, 66: 1.914, 68: 1.790, 73: 1.525, 74: 1.486, 76: 1.397, 77: 1.354, 78: 1.316, 79: 1.287 };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  function empty(n) { return n === 43 || n === 61 || n === 75; }
  function rule(n) { return n <= 47 ? 1215.2 / Math.pow(n - 1, 2) : Math.pow(81 / (n - 7.4), 2); }
  function at(w) { return SX + SW * Math.log(w / 0.5) / Math.log(20); }
  return {
    view: "0 0 540 260",
    model: function (v) {
      var n, here = 0, gaps = 0, p = v.place;
      for (n = 13; n <= p; n++) { if (n in LINES) here += 1; if (empty(n)) gaps += 1; }
      return { wave: rule(p), here: here, gaps: gaps,
        say: empty(p) ? "p" + p : p === 27 ? "cobalt" : p === 45 ? "rhodium" : p === 79 ? "last" : !(p in LINES) ? "known" : p <= 47 ? "here-k" : "here-l" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="260"/>'], n, x, y, k, p = v.place, got = LINES[p], gx;
      function text(x, y, words, side, colour, bold) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + (colour ? ";fill:" + colour + ";stroke:none" : "") + '" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      for (n = 13; n <= 79; n++) {
        k = n - 13; x = X0 + CELL * (k % 17); y = Y0 + CELL * Math.floor(k / 17);
        out.push('<rect x="' + (x + 2) + '" y="' + (y + 2) + '" width="26" height="26" rx="2" ' + (n > p ? 'fill="none" stroke-dasharray="2 3" stroke-width="1" ' + ink("stroke", GREY) :
          empty(n) ? 'fill="#fff" stroke-width="2.4" stroke="' + ORANGE + '"' : n in LINES ? 'fill="' + BLUE + '" stroke="none"' : 'fill="#E2E6EC" stroke-width="1" stroke="' + GREY + '"') + "/>");
        text(x + 15, y + 19, String(n), "middle", n > p ? "" : empty(n) ? ORANGE : n in LINES ? "#fff" : "#4B5563", empty(n) && n <= p);
        if (n === p) out.push('<rect x="' + (x - 0.5) + '" y="' + (y - 0.5) + '" width="31" height="31" rx="4" fill="none" stroke-width="2" class="line"/>');
      }
      // the plate with the scale of wavelength, each doubling has the same width
      text(20, 152, vi ? "Vạch " + (p <= 47 ? "K" : "L") + " theo quy tắc: " + t.num(m.wave, 3) + " Å" : p <= 47 ? "K line by the rule: " + t.num(m.wave, 3) + " Å" : "L line by the rule: " + t.num(m.wave, 3) + " Å", "start", "", true);
      text(520, 152, got ? (vi ? "trong bảng: " : "in the table: ") + t.num(got, 3) + " Å" : vi ? "trong bảng: không có" : "in the table: none", "end", "", true);
      out.push('<rect x="' + SX + '" y="162" width="' + SW + '" height="46" fill="#F3F4F6" stroke-width="1" ' + ink("stroke", GREY) + "/>");
      gx = at(m.wave);
      out.push('<line x1="' + t.f2(gx) + '" y1="162" x2="' + t.f2(gx) + '" y2="185" stroke="' + ORANGE + '" stroke-width="2.5" stroke-dasharray="4 3"/>');
      if (got) out.push('<line x1="' + t.f2(at(got)) + '" y1="185" x2="' + t.f2(at(got)) + '" y2="208" stroke="' + BLUE + '" stroke-width="3"/>');
      [0.5, 1, 2, 4, 8].forEach(function (w) { out.push('<line class="line" style="stroke-width:1" x1="' + t.f2(at(w)) + '" y1="208" x2="' + t.f2(at(w)) + '" y2="213"/>'); text(at(w), 226, t.num(w, w < 1 ? 1 : 0), "middle"); });
      text(270, 248, vi ? "bước sóng (Å); nửa trên: quy tắc, nửa dưới: bảng" : "wavelength in Å; upper half: rule, lower half: table", "middle");
      return out.join("");
    }
  };
})());
