/* T4, chapter 7: the five boxes of the Solvay process and a purse with what is in the works after each of them. */
chbFigure("ring-for-ammonia", (function () {
  var W = 440, H = 262, RED = "#B4452C", VIOLET = "#6D28D9", GREY = "#64748B",
    SPOT = [null, [48, 66], [142, 66], [236, 66], [48, 156], [142, 156]],
    NAME = {en: ["", "1 kiln", "2 tower", "3 drum", "4 slaker", "5 still"], vi: ["", "1 lò nung", "2 tháp", "3 trống", "4 tôi vôi", "5 chưng"]},
    PURSE = [
      {NaCl: 2, "CaCO₃": 1, "NH₃": 2, "CO₂": 1, "H₂O": 2},
      {NaCl: 2, CaO: 1, "NH₃": 2, "CO₂": 2, "H₂O": 2},
      {CaO: 1, "NaHCO₃": 2, "NH₄Cl": 2},
      {CaO: 1, "Na₂CO₃": 1, "NH₄Cl": 2, "CO₂": 1, "H₂O": 1},
      {"Ca(OH)₂": 1, "Na₂CO₃": 1, "NH₄Cl": 2, "CO₂": 1},
      {"Na₂CO₃": 1, "CaCl₂": 1, "NH₃": 2, "CO₂": 1, "H₂O": 2},
    ];

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function line(x1, y1, x2, y2, hex) {
    var a = Math.atan2(y2 - y1, x2 - x1), d = "M" + x1 + " " + y1 + "L" + x2 + " " + y2;
    [2.6, -2.6].forEach(function (s) { d += "M" + x2 + " " + y2 + "L" + (x2 + 7 * Math.cos(a + s)).toFixed(1) + " " + (y2 + 7 * Math.sin(a + s)).toFixed(1); });
    return '<path fill="none" d="' + d + '" style="' + ink("stroke", hex) + ';stroke-width:1.6"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = PURSE[v.box];
      return {free: p["NH₃"] || 0, bound: p["NH₄Cl"] || 0, gas: p["CO₂"] || 0, ash: p["Na₂CO₃"] || 0, say: ["start", "kiln", "tower", "drum", "slaker", "still"][v.box]};
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], names = NAME[vi ? "vi" : "en"], purse = PURSE[v.box], k, y = 62;
      out.push(line(84, 66, 105, 66, GREY) + line(178, 66, 199, 66, GREY) + line(48, 84, 48, 137, GREY) + line(84, 156, 105, 156, GREY) + line(128, 84, 128, 137, GREY));
      out.push(line(158, 138, 158, 85, VIOLET) + '<path fill="none" d="M236 48V30H142" style="' + ink("stroke", VIOLET) + ';stroke-width:1.6"/>' + line(142, 30, 142, 47, VIOLET));
      out.push('<text class="num" x="164" y="115" text-anchor="start">NH₃</text><text class="num" x="122" y="115" text-anchor="end">NH₄Cl</text><text class="num" x="190" y="24" text-anchor="middle">CO₂</text>');
      for (k = 1; k <= 5; k++) {
        out.push('<rect x="' + (SPOT[k][0] - 36) + '" y="' + (SPOT[k][1] - 18) + '" width="72" height="36" rx="5" style="' + (k === v.box ? ink("fill", RED, 25) + ";" + ink("stroke", RED) + ";stroke-width:2.4" : ink("fill", GREY, 8) + ";" + ink("stroke", GREY) + ";stroke-width:1.2") + '"/>');
        out.push('<text class="lab" x="' + SPOT[k][0] + '" y="' + (SPOT[k][1] + 4) + '" text-anchor="middle">' + names[k] + "</text>");
      }
      if (v.box < 2) {
        out.push('<text class="lab" x="12" y="24" text-anchor="start">' + (vi ? "vào: muối, đá vôi" : "in: salt, limestone") + "</text>");
      }
      if (v.box === 5) {
        out.push('<text class="lab" x="12" y="206" text-anchor="start">' + (vi ? "ra: soda Na₂CO₃, calcium chloride CaCl₂" : "out: soda ash Na₂CO₃, calcium chloride CaCl₂") + "</text>");
      }
      out.push('<rect x="290" y="38" width="140" height="196" rx="8" style="' + ink("fill", RED, 6) + ";" + ink("stroke", RED) + ';stroke-width:1.4"/>');
      out.push('<text class="lab" x="360" y="28" text-anchor="middle">' + (vi ? "trong nhà máy" : "in the works now") + "</text>");
      Object.keys(purse).forEach(function (name) {
        var mine = name === "NH₃" || name === "NH₄Cl" ? VIOLET : GREY, i;
        for (i = 0; i < purse[name]; i++) {
          out.push('<rect x="' + (302 + 60 * i) + '" y="' + (y - 14) + '" width="56" height="26" rx="4" style="' + ink("fill", mine, 14) + ";" + ink("stroke", mine) + ';stroke-width:1.2"/>');
          out.push('<text class="num" x="' + (330 + 60 * i) + '" y="' + (y + 3.5) + '" text-anchor="middle">' + name + "</text>");
        }
        y += 36;
      });
      out.push('<text class="num" x="12" y="250" text-anchor="start">' + (vi ? "đếm cho hai lượt qua tháp" : "counted for two passes through the tower") + "</text>");
      return out.join("");
    },
  };
})());
