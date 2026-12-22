/* P2, chapter 7: one iodide ion goes round. Left, the circle with the ion at the place where it is now; right, the box with the
   peroxide that is left and the water and oxygen that are made. The atoms of the box are counted in the model: with n steps
   done there are 12 - n peroxide, n water and n/2 (rounded down) oxygen molecules, and an oxygen atom on iodine when n is odd. */
chbFigure("iodide-cycle", (function () {
  var W = 400, H = 210, ALL = 12, CX = 92, CY = 108, R = 62, IOD = "#590674", OXY = "#C30503";

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function ball(x, y, r, colour) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + colour + '" stroke="#1F2328" stroke-width="0.7"/>';
  }
  function sub(s) { return s.replace(/_(\d)/g, '<tspan dy="3" font-size="8">$1</tspan><tspan dy="-3">\u200b</tspan>').replace(/-/g, "\u207b"); }
  var DRAW = {
    peroxide: function (x, y) { return ball(x - 8, y - 6, 3, "#fff") + ball(x + 8, y + 6, 3, "#fff") + ball(x - 4.5, y, 4.6, OXY) + ball(x + 4.5, y, 4.6, OXY); },
    water: function (x, y) { return ball(x - 5, y + 4, 3, "#fff") + ball(x + 5, y + 4, 3, "#fff") + ball(x, y - 1, 4.6, OXY); },
    oxygen: function (x, y) { return ball(x - 4, y, 4.6, OXY) + ball(x + 4, y, 4.6, OXY); },
  };
  function row(kind, n, y, words) {
    var out = [text("lab", 196, y + 4, sub(words), "start")], i;
    for (i = 0; i < n; i++) out.push(DRAW[kind](252 + 23 * (i % 6), y + 22 * Math.floor(i / 6)));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.steps, left = ALL - n, oxygen = Math.floor(n / 2), odd = n % 2;
      // every oxygen atom is counted: 2 in peroxide, 1 in water, 2 in oxygen, 1 on iodine after an odd step
      if (2 * left + n + 2 * oxygen + odd !== 2 * ALL) throw new Error("an oxygen atom is lost");
      return { water: n, oxygen: oxygen, iodine: 1, left: left, odd: odd,
        say: n === 0 ? "zero" : n === ALL ? "end" : odd ? "half" : "back" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function arc(a, b, on) {
        var p = [a, b].map(function (d) { d *= Math.PI / 180; return [CX + R * Math.cos(d), CY + R * Math.sin(d)]; });
        var u = b * Math.PI / 180, tx = -Math.sin(u), ty = Math.cos(u), q = p[1];
        var tip = [[q[0] + 7 * tx, q[1] + 7 * ty], [q[0] - 4 * ty, q[1] + 4 * tx], [q[0] + 4 * ty, q[1] - 4 * tx]];
        var o = ' stroke-opacity="' + (on ? 1 : 0.35) + '"';
        return '<path d="M' + p[0].map(t.f2).join(",") + " A" + R + "," + R + " 0 0 1 " + q.map(t.f2).join(",") + '" fill="none" stroke="#9A6FC4" stroke-width="2.4"' + o + "/>" +
          '<polygon fill="#9A6FC4" fill-opacity="' + (on ? 1 : 0.35) + '" points="' + tip.map(function (z) { return z.map(t.f2).join(","); }).join(" ") + '"/>';
      }
      // the arc that was walked last is dark
      out.push(arc(-62, 48, m.odd === 1), arc(118, 238, m.odd === 0 && v.steps > 0));
      out.push(text("lab", CX + R - 8, CY + 4, vi ? "bước 1" : "step 1", "end"), text("lab", CX - R + 8, CY + 4, vi ? "bước 2" : "step 2", "start"));
      out.push(text("lab", CX, CY - R - 20, sub("I-")), text("lab", CX, CY + R + 27, sub("IO-")));
      var y = m.odd ? CY + R : CY - R;
      out.push(ball(m.odd ? CX - 9 : CX, y, 11, IOD));
      if (m.odd) out.push(ball(CX + 10, y, 9, OXY));
      out.push(row("peroxide", m.left, 30, "H_2O_2"), row("water", m.water, 90, "H_2O"), row("oxygen", m.oxygen, 150, "O_2"));
      out.push('<line class="grid" x1="180" y1="12" x2="180" y2="198"/>');
      out.push(text("num", 196, 196, (vi ? "số vòng đã đủ: " : "full turns: ") + m.oxygen, "start"));
      return out.join("");
    },
  };
})());
