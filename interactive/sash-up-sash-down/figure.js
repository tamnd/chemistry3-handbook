/* F2, chapter 3: a hood from the side. The arrows in the opening are as long as the air is fast; the bar at the right is the air of an hour. */
chbFigure("sash-up-sash-down", (function () {
  var W = 440, H = 300, X = 150, FLOOR = 250, K = 2.2, V0 = 0.51, H0 = 45, WIDE = 1.5, AIR = "#3B78A8", WARM = "#B3471B", GOOD = "#3E7D4F";

  function line(x1, y1, x2, y2, colour, w) {
    return '<path d="M' + x1 + " " + y1 + "L" + x2 + " " + y2 + '" stroke="' + colour + '" stroke-width="' + w + '" fill="none"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var speed = v.kind === 1 ? V0 * H0 / v.sash : V0;
      var say = v.kind === 2 ? "held" : speed < 0.4 ? "weak" : speed <= 0.6 ? "good" : speed <= 0.76 ? "strong" : "fast";
      return { speed: speed, flow: 3600 * speed * WIDE * v.sash / 100, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y = FLOOR - K * v.sash, n = Math.max(1, Math.round(v.sash / 12)), len = 62 * m.speed, k, a;
      out.push('<rect x="' + X + '" y="60" width="160" height="190" fill="#EAF1F7"/>');
      out.push('<path d="M' + X + " 105V60H255V30M285 30V60H310V" + FLOOR + '" fill="none" stroke="#1a1a1a" stroke-width="2.4"/>');
      out.push('<rect x="' + (X - 8) + '" y="' + FLOOR + '" width="' + (168) + '" height="12" fill="#A6ABB3" stroke="#1a1a1a"/>');
      out.push(line(284, 236, 284, 118, "#5F6B78", 4) + line(284, 118, 250, 84, "#5F6B78", 4));
      /* the glass */
      out.push('<rect x="' + (X + 3) + '" y="' + t.f2(Math.max(66, y - 95)) + '" width="6" height="' + t.f2(y - Math.max(66, y - 95)) + '" fill="' + AIR + '"/>');
      out.push(line(X - 3, t.f2(y), X + 15, t.f2(y), "#1a1a1a", 4));
      /* the work */
      out.push('<path d="M205 ' + FLOOR + "L217 224V210H225V224L237 " + FLOOR + 'Z" fill="#D9A38D" stroke="#1a1a1a" stroke-width="1.5"/>');
      /* the air: arrows in the opening */
      for (k = 0; k < n; k++) {
        a = FLOOR - K * v.sash * (k + 0.5) / n;
        out.push(line(t.f2(X - 10 - len), t.f2(a), X - 14, t.f2(a), AIR, 2.4));
        out.push('<path d="M' + (X - 4) + " " + t.f2(a) + "l-12 -5v10z" + '" fill="' + AIR + '"/>');
      }
      out.push('<text class="num" x="62" y="282" text-anchor="middle">' + String(m.speed.toFixed(2)).replace(".", vi ? "," : ".") + " m/s</text>");
      out.push('<text class="num" x="' + (X + 22) + '" y="' + t.f2(Math.min(y + 18, FLOOR - 6)) + '">' + v.sash + " cm</text>");
      /* the bar of the air: 1800 cubic metres fill it */
      a = 180 * m.flow / 1800;
      out.push('<rect x="362" y="' + t.f2(FLOOR - a) + '" width="34" height="' + t.f2(a) + '" fill="' + (m.flow > 1300 ? WARM : GOOD) + '" fill-opacity="0.55"/>');
      out.push('<path d="M362 60V' + FLOOR + "H396V60" + '" fill="none" stroke="#1a1a1a" stroke-width="1.6"/>');
      out.push('<text class="num" x="379" y="' + t.f2(FLOOR - a - 6) + '" text-anchor="middle">' + Math.round(m.flow) + "</text>");
      out.push('<text class="lab" x="379" y="282" text-anchor="middle">' + (vi ? "m³ mỗi giờ" : "m³ in an hour") + "</text>");
      return out.join("");
    },
  };
})());
