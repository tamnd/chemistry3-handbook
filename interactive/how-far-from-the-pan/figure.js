/* F2, chapter 1: a cooker with a pan of hot oil. The reader turns the handle, leads the child away and turns off the heat, in any
   order, and the list of what can still happen follows. See figure.yaml. The colours are those of figs/F2/_f2_01.py, mixed with
   the ink of the page so that they can be seen on a dark page. */
chbFigure("how-far-from-the-pan", (function () {
  var W = 400, H = 250, HOT = "#B3471B", OIL = "#C08A1E", STEEL = "#5F6B78", CLOTH = "#8A5A2B", TOWEL = "#3F7D55", SKIN = "#C98F62", FIRE = "#E07A1F";
  var LIST = {
    en: ["the pan is pulled down", "the frying oil spits at the child", "the oil gets too hot and burns", "the towel catches fire", "somebody touches the hot pan"],
    vi: ["chảo bị kéo đổ", "dầu đang rán bắn vào em bé", "dầu quá nóng và bốc cháy", "khăn bén lửa", "có người chạm vào chảo nóng"],
  };

  function can(v) {
    var near = v.child === 0, hot = v.heat === 0;
    return [near && v.handle === 0, near && hot, hot, hot, true];
  }
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function line(points, hex, width) {
    return '<polyline points="' + points + '" fill="none" stroke-width="' + width + '" stroke-linecap="round" stroke-linejoin="round" style="' + ink("stroke", hex) + '"/>';
  }
  function box(x, y, w, h, hex, part) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="2" stroke-width="1" style="' + ink("fill", hex, part) + ";" + ink("stroke", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = can(v).filter(Boolean).length;
      return { left: n, say: n === 5 ? "all" : n === 1 ? "one" : v.heat === 1 && v.handle === 0 && v.child === 0 ? "heat" : "some" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], marks = can(v), words = LIST[t.lang] || LIST.en, i, x;
      out.push('<line class="axis" x1="6" y1="226" x2="168" y2="226"/>');
      out.push(box(78, 146, 74, 80, STEEL, 25), box(88, 164, 54, 40, STEEL, 55));
      for (i = 0; i < 4; i++) out.push('<circle cx="' + (91 + 16 * i) + '" cy="154" r="3.6" fill="none" stroke-width="1" style="' + ink("stroke", STEEL) + '"/>');
      out.push(box(96, 142, 38, 4, STEEL, 80));
      if (v.heat === 0) {
        for (i = 0; i < 6; i++) {
          x = 99 + 6.4 * i;
          out.push('<path d="M' + (x - 2.6) + ' 141 Q' + (x - 3.4) + " 135 " + x + " 129 Q" + (x + 3.4) + " 135 " + (x + 2.6) + ' 141 Z" fill="' + FIRE + '"/>');
        }
      }
      out.push('<polygon points="89,120 141,120 139,126 91,126" fill="' + OIL + '"/>');
      out.push(line(v.handle === 0 ? "86,117 44,112" : "111,113 119,113", STEEL, v.handle === 0 ? 5 : 8));
      out.push(line("85,111 90,127 140,127 145,111", STEEL, 2.4));
      out.push(line("128,40 166,40", STEEL, 2), '<path d="M134 40 L162 40 L163 76 L159 92 L150 89 L141 93 L133 88 Z" stroke-width="1.2" style="' + ink("fill", TOWEL, 45) + ";" + ink("stroke", TOWEL) + '"/>');
      if (v.child === 0) {
        out.push(line("30,202 30,222", STEEL, 7), line("42,202 42,222", STEEL, 7), box(24, 164, 24, 40, CLOTH, 75));
        out.push(line("45,168 51,146 50,124", CLOTH, 6), line("27,168 21,184 26,196", CLOTH, 6));
        out.push('<circle cx="36" cy="150" r="12" stroke-width="1.2" style="' + ink("fill", SKIN, 60) + ";" + ink("stroke", SKIN) + '"/>', '<circle cx="50" cy="121" r="4" style="' + ink("fill", SKIN) + '"/>');
        out.push('<path d="M24 149 A12 12 0 0 1 48 149 L42 143 L30 143 Z" fill="#3D2B1F" stroke="none"/>');
      }
      words.forEach(function (w, k) {
        var y = 58 + 34 * k;
        out.push('<line class="grid" x1="184" y1="' + (y + 17) + '" x2="394" y2="' + (y + 17) + '"/>');
        out.push(marks[k] ? '<circle cx="195" cy="' + y + '" r="6" style="' + ink("fill", HOT) + '"/>' : '<circle cx="195" cy="' + y + '" r="5" fill="none" stroke-width="1" style="' + ink("stroke", STEEL) + '"/>');
        out.push('<text class="lab" x="208" y="' + (y + 4) + '" text-anchor="start"' + (marks[k] ? "" : ' opacity="0.45" text-decoration="line-through"') + ">" + w + "</text>");
      });
      return out.join("");
    },
  };
})());
