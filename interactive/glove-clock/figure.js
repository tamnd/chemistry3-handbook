/* F2, chapter 3: a film with molecules on their way, and a clock. The front of the molecules goes with the root of the time and is at the inside when the clock says so. */
chbFigure("glove-clock", (function () {
  var W = 440, H = 300, X = 16, WIDE = 210, TOP = 62, K = 46, REST = [1, 5, 7, 16, 29], MOVES = 7.8 / 11.3, LIQ = "#B3471B", GLOVE = "#2F6F9F", SKIN = "#C98F62";
  var CX = 336, CY = 142, R = 82, N = 44;

  function place(k) {
    /* a fixed crowd: x is spread evenly, and the depth is a share of the way of the fastest one */
    var q = (k + 0.5) / N;
    return { x: X + 8 + (WIDE - 16) * ((k * 0.61803 + 0.21) % 1), q: Math.pow(1 - q, 1.6) };
  }
  function hand(share, r) {
    var a = 2 * Math.PI * share;
    return [CX + r * Math.sin(a), CY - r * Math.cos(a)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var time = REST[v.liquid - 1] * v.thick * v.thick * (v.moves === 2 ? MOVES : 1), left = Math.max(0, time - v.minutes);
      return { time: time, left: left, say: left === 0 ? "through" : v.minutes > time / 2 ? "soon" : "dry" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], h = K * v.thick, base = TOP + h, front = Math.sqrt(v.minutes / m.time), k, p, d, y, a, b;
      /* liquid, film, air, skin */
      out.push('<rect x="' + X + '" y="' + (TOP - 34) + '" width="' + WIDE + '" height="34" fill="' + LIQ + '" fill-opacity="0.18"/>');
      out.push('<rect x="' + X + '" y="' + TOP + '" width="' + WIDE + '" height="' + t.f2(h) + '" fill="' + GLOVE + '" fill-opacity="0.18" stroke="' + GLOVE + '"/>');
      for (k = 1; k < 4 * v.thick; k++) {
        y = TOP + k * K / 4;
        a = v.moves === 2 ? 5 : 2;
        out.push('<path d="M' + X + " " + t.f2(y) + "q26 " + (-2 * a) + " 52 0t52 0t52 0t54 0" + '" fill="none" stroke="' + GLOVE + '" stroke-opacity="0.45"/>');
      }
      out.push('<rect x="' + X + '" y="' + t.f2(base + 24) + '" width="' + WIDE + '" height="12" fill="' + SKIN + '" fill-opacity="0.6"/>');
      out.push('<text class="lab" x="' + X + '" y="' + (TOP - 42) + '">' + (vi ? "chất lỏng" : "liquid") + "</text>");
      out.push('<text class="lab" x="' + X + '" y="' + t.f2(base + 52) + '">' + (vi ? "da" : "skin") + "</text>");
      for (k = 0; k < 22; k++) {
        out.push('<circle cx="' + t.f2(X + 6 + (WIDE - 12) * ((k * 0.7549 + 0.4) % 1)) + '" cy="' + t.f2(TOP - 29 + 24 * ((k * 0.5698 + 0.1) % 1)) + '" r="3" fill="' + LIQ + '"/>');
      }
      for (k = 0; k < N && v.minutes > 0; k++) {
        p = place(k);
        d = p.q / place(0).q * front;
        y = d < 1 ? TOP + 3 + (h - 3) * d : base + 5 + 13 * ((k * k * 0.2887 + 0.3) % 1);
        out.push('<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(y) + '" r="3" fill="' + LIQ + '" stroke="#fff" stroke-width="0.6"/>');
      }
      /* the clock of one hour */
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="#fff" stroke="#1a1a1a" stroke-width="1.6"/>');
      if (v.minutes === 60) {
        out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + (R - 12) + '" fill="' + LIQ + '" fill-opacity="0.3"/>');
      } else if (v.minutes > 0) {
        a = hand(0, R - 12);
        b = hand(v.minutes / 60, R - 12);
        out.push('<path d="M' + CX + " " + CY + "L" + t.f2(a[0]) + " " + t.f2(a[1]) + "A" + (R - 12) + " " + (R - 12) + " 0 " + (v.minutes > 30 ? 1 : 0) + " 1 " + t.f2(b[0]) + " " + t.f2(b[1]) + 'Z" fill="' + LIQ + '" fill-opacity="0.3"/>');
      }
      for (k = 0; k < 12; k++) {
        a = hand(k / 12, R - 8);
        b = hand(k / 12, R);
        out.push('<path d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "L" + t.f2(b[0]) + " " + t.f2(b[1]) + '" stroke="#1a1a1a"/>');
      }
      if (m.time <= 60) {                         /* the mark where the first ones arrive */
        a = hand(m.time / 60, R - 16);
        b = hand(m.time / 60, R + 8);
        out.push('<path d="M' + t.f2(a[0]) + " " + t.f2(a[1]) + "L" + t.f2(b[0]) + " " + t.f2(b[1]) + '" stroke="' + GLOVE + '" stroke-width="4"/>');
      }
      b = hand(v.minutes / 60, R - 14);
      out.push('<path d="M' + CX + " " + CY + "L" + t.f2(b[0]) + " " + t.f2(b[1]) + '" stroke="' + LIQ + '" stroke-width="2.6"/>');
      out.push('<text class="num" x="' + CX + '" y="' + (CY + R + 24) + '" text-anchor="middle">' + v.minutes + (vi ? " phút" : " min") + "</text>");
      out.push('<text class="lab" x="' + CX + '" y="' + (CY + R + 44) + '" text-anchor="middle" fill="' + GLOVE + '">' + (m.time <= 60 ? (vi ? "vạch xanh: tới nơi" : "blue mark: they arrive") : (vi ? "hơn một giờ" : "more than an hour")) + "</text>");
      return out.join("");
    },
  };
})());
