/* P3, chapter 6: the entropy of the system and of the room for a change of your choice at constant temperature and pressure, their sum, and the sum times -T.
   See figure.yaml. */
chbFigure("room-pays", (function () {
  var W = 400, H = 225, Y0 = 112, SYS = "#334155", HEAT = "#BE123C", SUM = "#7E22CE", FREE = "#0F766E";
  var WORDS = { en: ["system", "room", "sum", "\u2212T \u00d7 sum"], vi: ["h\u1ec7", "c\u0103n ph\u00f2ng", "t\u1ed5ng", "\u2212T \u00d7 t\u1ed5ng"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var room = -1000 * v.h / v.t, sum = v.s + room, g = v.h - v.t * v.s / 1000;
      return { room: room, sum: sum, g: g, say: Math.abs(g) < 1 ? "level" : g > 0 ? "stays" : v.h > 0 ? "cold" : "runs" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, list = [[v.s, SYS], [m.room, HEAT], [m.sum, SUM]];
      function text(px, py, a) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="middle">' + a + "</text>"); }
      function bar(x, value, scale, col) {
        var h = value * scale, y = h > 0 ? Y0 - h : Y0;
        o.push('<rect x="' + (x - 24) + '" y="' + y.toFixed(1) + '" width="48" height="' + Math.max(1, Math.abs(h)).toFixed(1) + '" stroke-width="1.2" style="' + ink("fill", col, 45) + ";" + ink("stroke", col) + '"/>');
      }
      for (k = 0; k < 3; k++) {
        bar(55 + 72 * k, list[k][0], 0.15, list[k][1]);
        text(55 + 72 * k, list[k][0] > 0 ? Y0 - 0.15 * list[k][0] - 5 : Y0 - 0.15 * list[k][0] + 14, t.num(list[k][0], 0));
        text(55 + 72 * k, 217, w[k]);
      }
      bar(330, m.g, 0.7, FREE);
      text(330, m.g > 0 ? Y0 - 0.7 * m.g - 5 : Y0 - 0.7 * m.g + 14, t.num(Math.abs(m.g) < 0.05 ? 0 : m.g, 1)); text(330, 217, w[3]);
      o.push('<line x1="22" x2="240" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.4" style="' + ink("stroke", SYS) + '"/>');
      o.push('<line x1="290" x2="370" y1="' + Y0 + '" y2="' + Y0 + '" stroke-width="1.4" style="' + ink("stroke", SYS) + '"/>');
      text(127, 14, "J/K"); text(330, 14, "kJ");
      return o.join("");
    },
  };
})());
