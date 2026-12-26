/* P5, chapter 10: a wave that dies after a time that you choose, and the tones that are in it. */
chbFigure("cut-the-wave", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", TONE = 10, AX = 30, BX = 262, SX = 306, TX = 524, Y0 = 232, Y1 = 46, MID = 139;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function say(v, digits, vi) { var s = v.toFixed(digits); return vi ? s.replace(".", ",") : s; }
  function wx(t) { return AX + (BX - AX) * t / 2; }
  function wy(a) { return MID - 88 * a; }
  function sx(f) { return SX + (TX - SX) * (f - 5) / 10; }
  function sy(a) { return Y0 - (Y0 - Y1) * a / 1.05; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      return { swings: TONE * v.life, width: 1 / (Math.PI * v.life), say: v.life <= 0.2 ? "short" : v.life < 1 ? "middle" : v.life < 2 ? "long" : "longest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], a = [], b = [], e = [], k, u;
      for (k = 0; k <= 800; k++) { u = k / 400; a.push([wx(u), wy(Math.exp(-u / v.life) * Math.cos(2 * Math.PI * TONE * u))]); }
      for (k = 0; k <= 80; k++) { u = k / 40; e.push([wx(u), wy(Math.exp(-u / v.life))]); }
      for (k = 0; k <= 500; k++) { u = 5 + k / 50; b.push([sx(u), sy(1 / (1 + Math.pow(2 * (u - TONE) / m.width, 2)))]); }
      out.push(line(AX, Y0, BX, Y0, GREY, 1.4), line(SX, Y0, TX, Y0, GREY, 1.4));
      for (k = 0; k <= 2; k++) {
        out.push(line(wx(k), Y0, wx(k), Y0 + 5, GREY, 1.2), words(wx(k), Y0 + 19, String(k), "middle"));
        out.push(line(sx(5 + 5 * k), Y0, sx(5 + 5 * k), Y0 + 5, GREY, 1.2), words(sx(5 + 5 * k), Y0 + 19, String(5 + 5 * k), "middle"));
      }
      out.push(words(AX, 24, vi ? "sóng" : "the wave", "start", true), words(SX, 24, vi ? "các tần số có trong sóng" : "the tones in it", "start", true));
      out.push(words(BX, 276, vi ? "thời gian" : "time", "end"), words(TX, 276, vi ? "tần số, số dao động trong một đơn vị" : "tone, swings in one unit", "end"));
      out.push(path(a, BLUE, 1.2), path(e, ORANGE, 1.6, true), path(b, BLUE, 2.2));
      out.push(line(wx(v.life), Y0, wx(v.life), wy(Math.exp(-1)), ORANGE, 1.4, true));
      out.push('<circle r="4.5" cx="' + wx(v.life).toFixed(1) + '" cy="' + wy(Math.exp(-1)).toFixed(1) + '" ' + ink("fill", ORANGE) + "/>");
      out.push(words(BX, 40, (vi ? "còn 1/e lúc " : "down to 1/e after ") + say(v.life, 1, vi), "end"));
      out.push(line(Math.max(sx(TONE - m.width / 2), SX), sy(0.5), Math.min(sx(TONE + m.width / 2), TX), sy(0.5), ORANGE, 2.6));
      out.push(words(TX, 64, (vi ? "rộng " : "width ") + say(m.width, 2, vi), "end", true));
      return out.join("");
    }
  };
})());
