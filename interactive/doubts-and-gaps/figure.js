/* F6, chapter 9: the eleven question marks of the sheet of 1869, one after the other in the order of the weights. Blue and dashed:
   somebody is missing. Orange: a card that is there and is not believed. */
chbFigure("doubts-and-gaps", (function () {
  var LINES = [
    ",,,Ti 50,Zr 90,? 180",
    ",,,V 51,Nb 94,Ta 182",
    ",,,Cr 52,Mo 96,W 186",
    ",,,Mn 55,Rh 104.4,Pt 197.4",
    ",,,Fe 56,Ru 104.4,Ir 198",
    ",,,Ni Co 59,Pd 106.6,Os 199",
    "H 1,,,Cu 63.4,Ag 108,Hg 200",
    ",Be 9.4,Mg 24,Zn 65.2,Cd 112,",
    ",B 11,Al 27.4,? 68,U 116,Au 197?",
    ",C 12,Si 28,? 70,Sn 118,",
    ",N 14,P 31,As 75,Sb 122,Bi 210?",
    ",O 16,S 32,Se 79.4,Te 128?,",
    ",F 19,Cl 35.5,Br 80,I 127,",
    "Li 7,Na 23,K 39,Rb 85.4,Cs 133,Tl 204",
    ",,Ca 40,Sr 87.6,Ba 137,Pb 207",
    ",,? 45,Ce 92,,",
    ",,?Er 56,La 94,,",
    ",,?Y 60,Di 95,,",
    ",,?In 75.6,Th 118?,,"
  ];
  var MARKS = ["? 45", "?Er 56", "?Y 60", "? 68", "? 70", "?In 75.6", "Th 118?", "Te 128?", "? 180", "Au 197?", "Bi 210?"], ORANGE = "#B45309", BLUE = "#1D4ED8";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function gap(b) { return b.charAt(0) === "?" && b.charAt(1) === " "; }

  return {
    view: "0 0 540 326",
    model: function (v) {
      var seen = MARKS.slice(0, v.step), b = seen[v.step - 1], g = seen.filter(gap).length;
      return { gaps: g, doubts: seen.length - g, weight: +b.replace(/[^0-9.]/g, ""), say: gap(b) ? "g" + b.slice(2) : b.replace(/[^A-Za-z]/g, "").toLowerCase() };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="326"/>'];
      LINES.forEach(function (row, i) { row.split(",").forEach(function (b, j) {
        if (!b) return;
        var x = 5 + 89 * j, y = 5 + 16.7 * i, k = MARKS.indexOf(b), on = k >= 0 && k < v.step, here = k === v.step - 1, c = gap(b) ? BLUE : ORANGE;
        out.push('<rect x="' + x + '" y="' + t.f2(y) + '" width="84" height="14.5" rx="2" stroke-width="' + (here ? 2.8 : on ? 1.5 : 0.7) + '" ' +
          (on && gap(b) ? 'stroke-dasharray="4 3" ' : "") + (on ? 'fill="' + c + '" fill-opacity="0.16" ' + ink("stroke", c) : 'fill="none" ' + ink("stroke", "#8A93A0")) + "/>");
        out.push('<text class="lab" style="font-size:11px"' + (on ? "" : ' opacity="0.5"') + ' text-anchor="middle" x="' + (x + 42) + '" y="' + t.f2(y + 11.2) + '">' +
          (k >= 0 && !on ? (gap(b) ? "" : b.replace(/\?/g, "")) : b.replace("Ni Co", "Ni, Co")).replace(/\d+\.\d/, function (d) { return t.num(+d, 1); }) + "</text>");
      }); });
      return out.join("");
    }
  };
})());
