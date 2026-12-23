/* S15, chapter 3: the atoms of a formula go to a scale for one mole, kind by kind, and the display shows the sum.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-03-add-up-the-formula.py. */
chbFigure("add-up-the-formula", (function () {
  var W = 400, H = 210, MARK = "#0F6868";
  var MASS = { H: 1.008, C: 12.01, O: 16.00, Ca: 40.08 };                      // the numbers on the tiles, in g/mol
  var LOOK = { H: ["#FFFFFF", "#1F2328"], C: ["#43474D", "#FFFFFF"], O: ["#C30503", "#FFFFFF"], Ca: ["#A7E0FE", "#1F2328"] };   // the colours of the book
  // the formula, and its atoms kind by kind; the lower rows of the pile come first
  var THINGS = [["H\u2082O", ["H", "H", "O"], [2, 1]], ["CO\u2082", ["C", "O", "O"], [1, 2]],
    ["CaCO\u2083", ["Ca", "C", "O", "O", "O"], [2, 3]], ["Ca(OH)\u2082", ["Ca", "O", "O", "H", "H"], [1, 2, 2]]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function ball(x, y, s) {
    var r = s === "H" ? 13 : 16;
    return '<circle class="axis" cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + LOOK[s][0] + '" style="fill:' + LOOK[s][0] + '"/><text x="' + x + '" y="' + (y + 4.5)
      + '" text-anchor="middle" font-size="13" fill="' + LOOK[s][1] + '" style="fill:' + LOOK[s][1] + '">' + s + "</text>";
  }
  function digits(x) { return x === 0 ? 0 : x < 10 ? 3 : x < 99.95 ? 2 : 1; }   // four digits, as on the tiles

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = THINGS[v.thing - 1][1], k = Math.min(v.atoms, a.length), sum = 0, i;
      for (i = 0; i < k; i++) sum += MASS[a[i]];
      return { sum: sum, left: a.length - k, say: k === 0 ? "none" : k < a.length ? "part" : "all" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", g = THINGS[v.thing - 1], a = g[1], k = a.length - m.left, i, j, n = 0, y = 122, kinds = [], line = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 110, 20, (vi ? "một mol " : "one mole of ") + g[0]));
      for (i = 0; i < g[2].length; i++) {
        for (j = 0; j < g[2][i]; j++) {
          if (n < k) out.push(ball(110 + (j - (g[2][i] - 1) / 2) * 33, y, a[n]));
          n += 1;
        }
        y -= 31;
      }
      out.push('<rect class="axis" fill="none" x="50" y="140" width="120" height="5" rx="2"/><rect class="axis" fill="none" x="42" y="145" width="136" height="38" rx="5"/>');
      out.push('<rect class="ref" fill="none" x="62" y="151" width="96" height="26" rx="3"/>');
      out.push(text("lab", 110, 169, t.num(m.sum, digits(m.sum)) + " g"));
      for (i = 0; i < k; i++) {
        j = kinds.indexOf(a[i]);
        if (j < 0) { kinds.push(a[i]); line.push(1); } else line[j] += 1;
      }
      out.push(text("lab", 225, 45, vi ? "Đã lên cân" : "On the scale", "start"));
      for (i = 0; i < kinds.length; i++)
        out.push(text("lab", 225, 72 + 24 * i, line[i] + " \u00d7 " + kinds[i] + ":  " + line[i] + " \u00d7 " + t.num(MASS[kinds[i]], digits(MASS[kinds[i]])), "start"));
      if (kinds.length) {
        out.push('<line stroke-width="1.4" ' + ink("stroke", MARK) + ' x1="225" y1="' + (58 + 24 * (kinds.length + 0.2)) + '" x2="370" y2="' + (58 + 24 * (kinds.length + 0.2)) + '"/>');
        out.push(text("lab", 225, 82 + 24 * kinds.length, "= " + t.num(m.sum, digits(m.sum)) + " g", "start"));
      }
      if (m.left > 0) out.push(text("lab", 225, 182, (vi ? "còn thiếu: " : "still missing: ") + m.left, "start"));
      return out.join("");
    },
  };
})());
