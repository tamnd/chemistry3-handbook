/* P7, chapter 11: two arrows that turn at the same pace, their level shadows, and the two waves in time. The still twin is
   figs/P7/p7-11-turn-the-pointer.py. */
chbFigure("turn-the-pointer", (function () {
  var W = 400, H = 262, CX = 88, CY = 100, RV = 66, RJ = 46, AY = 196, X0 = 200, X1 = 382, V = 5.0, J = 0.22739;
  var TEAL = "#0F766E", GREY = "#6B7280", DARK = "#374151";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(p, q, hex, width, dash) {
    return '<line stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' x1="' + f1(p[0]) + '" y1="' + f1(p[1]) + '" x2="' + f1(q[0]) +
      '" y2="' + f1(q[1]) + '" ' + ink("stroke", hex) + "/>";
  }
  function curve(pts, hex, width, dash) {
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' points="' +
      pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" ' + ink("stroke", hex) + "/>";
  }
  function dot(p, r, hex) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function tip(r, turns) { var a = 2 * Math.PI * turns; return [CX + r * Math.cos(a), CY - r * Math.sin(a)]; }
  function wave(r, ahead) {
    var pts = [], k;
    for (k = 0; k <= 120; k++) pts.push([X0 + (X1 - X0) * k / 120, CY - r * Math.cos(2 * Math.PI * (k / 120 + ahead))]);
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 2 * Math.PI * v.turn, p = v.ahead * Math.PI / 180;
      return {
        volt: V * Math.cos(a), current: J * Math.cos(a + p),
        say: v.ahead === 0 ? "resistor" : v.ahead === 90 ? "layer" : v.ahead === -90 ? "coil" : v.ahead > 0 ? "ahead" : "behind",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var a = tip(RV, v.turn), b = tip(RJ, v.turn + v.ahead / 360), x = X0 + (X1 - X0) * v.turn, c = [CX, CY];
      [RV, RJ].forEach(function (r) { out.push('<circle fill="none" stroke-width="0.8" cx="' + CX + '" cy="' + CY + '" r="' + r + '" ' + ink("stroke", GREY) + "/>"); });
      out.push('<line class="axis" x1="10" y1="' + AY + '" x2="166" y2="' + AY + '"/>');
      out.push('<line class="axis" x1="' + CX + '" y1="' + (AY - 4) + '" x2="' + CX + '" y2="' + (AY + 4) + '"/>');
      out.push(line(a, [a[0], AY], TEAL, 0.8, "2 3"), line(b, [b[0], AY], DARK, 0.8, "2 3"));
      out.push(line(c, a, TEAL, 2.8), line(c, b, DARK, 2, "5 3"), dot(a, 4, TEAL), dot(b, 3.4, DARK), dot([a[0], AY], 4.5, TEAL), dot([b[0], AY], 3.6, DARK));
      out.push('<line class="axis" x1="' + X0 + '" y1="' + CY + '" x2="' + (X1 + 6) + '" y2="' + CY + '"/>');
      out.push(curve(wave(RV, 0), TEAL, 2.4), curve(wave(RJ, v.ahead / 360), DARK, 1.7, "5 3"));
      out.push(line([x, CY - RV - 6], [x, CY + RV + 6], GREY, 0.8), dot([x, CY - RV * Math.cos(2 * Math.PI * v.turn)], 4, TEAL));
      out.push(dot([x, CY - RJ * Math.cos(2 * Math.PI * (v.turn + v.ahead / 360))], 3.4, DARK));
      out.push(text("lab", CX, AY + 20, vi ? "hai cái bóng" : "the two shadows"));
      out.push(text("lab", (X0 + X1) / 2, AY + 2, vi ? "thời gian: một lần dao động" : "time: one swing"));
      out.push(line([72, 244], [100, 244], TEAL, 2.4), text("lab", 106, 248, vi ? "điện áp" : "voltage", "start"));
      out.push(line([222, 244], [250, 244], DARK, 1.7, "5 3"), text("lab", 256, 248, vi ? "dòng" : "current", "start"));
      return out.join("");
    },
  };
})());
