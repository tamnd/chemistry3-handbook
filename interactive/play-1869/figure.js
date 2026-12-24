/* F6, chapter 9: the cards of 1869 are laid by weight on the places of the sheet of 1869. The eight cards that cry out stay orange,
   and the five rare earths that do not fit stay brown. The new card has a thick line. */
chbFigure("play-1869", (function () {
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
  var ORDER = "H Li Be B C N O F Na Mg Al Si P S Cl K Ca Ti V Cr Mn Er Fe Ni Co Y Cu Zn As In Se Br Rb Sr Zr Ce La Nb Di Mo Rh Ru Pd Ag Cd U Th Sn Sb I Te Cs Ba Ta W Au Pt Ir Os Hg Tl Pb Bi".split(" ");
  var CRY = ["In", "U", "Th", "Te", "Au", "Hg", "Tl", "Pb"], RARE = ["Er", "Y", "Ce", "La", "Di"], ORANGE = "#B45309", BROWN = "#7A5C2E", BLUE = "#1D4ED8";
  var MASS = {};
  LINES.forEach(function (row) { row.split(",").forEach(function (b) {
    var p = b.replace(/\?/g, "").trim().split(" "), w = +p[p.length - 1];
    if (p.length > 1) p.slice(0, -1).forEach(function (s) { MASS[s] = w; });
  }); });
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function count(list, n) { return list.filter(function (s) { return ORDER.indexOf(s) < n; }).length; }

  return {
    view: "0 0 540 326",
    model: function (v) {
      var s = ORDER[v.step - 1];
      return { weight: MASS[s], cry: count(CRY, v.step), rare: count(RARE, v.step),
        say: CRY.indexOf(s) >= 0 ? s.toLowerCase() : RARE.indexOf(s) >= 0 ? "rare" : v.step === 63 ? "end" : v.step < 18 ? "easy" : "fits" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="326"/>'], now = ORDER[v.step - 1];
      LINES.forEach(function (row, i) { row.split(",").forEach(function (b, j) {
        if (!b || b.charAt(0) === "?" && b.charAt(1) === " ") return;
        var names = b.replace(/\?/g, "").trim().split(" ").slice(0, -1), on = names.filter(function (s) { return ORDER.indexOf(s) < v.step; });
        var x = 5 + 89 * j, y = 5 + 16.7 * i, s = names[0], c = CRY.indexOf(s) >= 0 ? ORANGE : RARE.indexOf(s) >= 0 ? BROWN : "";
        if (!on.length) { out.push('<rect class="line" style="stroke-width:0.6" opacity="0.25" x="' + x + '" y="' + t.f2(y) + '" width="84" height="14.5" rx="2"/>'); return; }
        var here = names.indexOf(now) >= 0;
        out.push('<rect x="' + x + '" y="' + t.f2(y) + '" width="84" height="14.5" rx="2" stroke-width="' + (here ? 2.6 : 1) + '" ' +
          (c ? 'fill="' + c + '" fill-opacity="0.18" ' : 'fill="none" ') + ink("stroke", c || (here ? BLUE : "#8A93A0")) + "/>");
        out.push('<text class="lab" style="font-size:11px" text-anchor="middle" x="' + (x + 42) + '" y="' + t.f2(y + 11.2) + '">' + on.join(", ") + " " + t.num(MASS[s], MASS[s] % 1 ? 1 : 0) + "</text>");
      }); });
      return out.join("");
    }
  };
})());
