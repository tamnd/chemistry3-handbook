/* F5, chapter 12: ten programs ask one service, and each asks once in a fixed time, whether an answer came or not. The service gives two
   answers in a second. The queue after t seconds is (10 / every - 2) t, and never less than zero. The still twin is
   figs/F5/f5-12-manners.py. */
chbFigure("queue-at-the-door", (function () {
  var W = 440, H = 240, X = 44, Y = 196, PW = 206, PH = 164, PROGRAMS = 10, SERVED = 2;
  function wait(every, s) { return Math.max(0, (PROGRAMS / every - SERVED) * s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rate = PROGRAMS / v.every, n = wait(v.every, 60);
      return { rate: rate, queue: n, late: n / SERVED, say: Math.abs(rate - SERVED) < 1e-9 ? "edge" : rate > SERVED ? "grows" : "calm" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function x(s) { return X + PW * s / 60; }
      function y(n) { return Y - PH * n / 200; }
      for (k = 0; k <= 200; k += 50) {
        if (k) out.push('<line class="grid" x1="' + X + '" y1="' + y(k) + '" x2="' + (X + PW) + '" y2="' + y(k) + '"/>');
        out.push('<text class="num" x="' + (X - 6) + '" y="' + (y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      }
      for (k = 0; k <= 60; k += 20) out.push('<text class="num" x="' + x(k) + '" y="' + (Y + 15) + '" text-anchor="middle">' + k + "</text>");
      out.push('<path class="line" fill="none" d="M' + X + " " + (Y - PH) + "V" + Y + "H" + (X + PW) + '"/>');
      out.push('<text class="lab" x="' + X + '" y="20">' + (vi ? "số câu hỏi đang chờ" : "questions that wait") + "</text>");
      out.push('<text class="lab" x="' + (X + PW / 2) + '" y="' + (Y + 33) + '" text-anchor="middle">' + (vi ? "giây" : "seconds") + "</text>");
      [[5, "#0F6868"], [4, "#B45309"]].forEach(function (q) {
        out.push('<path fill="none" stroke-width="1.4" stroke-dasharray="5 4" style="stroke:color-mix(in srgb, ' + q[1] + ' 76%, var(--ink, #1a1a1a))" d="M' + X + " " + Y + "L" + t.f2(x(60)) + " " + t.f2(y(wait(q[0], 60))) + '"/>');
      });
      out.push('<path fill="none" stroke-width="3" style="stroke:color-mix(in srgb, #1D4ED8 76%, var(--ink, #1a1a1a))" d="M' + X + " " + Y + "L" + t.f2(x(60)) + " " + t.f2(y(m.queue)) + '"/>');
      out.push('<text class="lab" x="' + (X + PW + 7) + '" y="' + t.f2(y(m.queue) + (m.queue < 12 ? -6 : 4)) + '">' + (vi ? "mỗi " : "every ") + t.num(v.every, v.every % 1 ? 1 : 0) + " s</text>");
      out.push('<rect x="396" y="66" width="36" height="78" fill="#B9945A" fill-opacity="0.35" stroke="currentColor" stroke-width="1.4"/><circle cx="403" cy="106" r="2.4" fill="currentColor"/>');
      out.push('<text class="num" x="436" y="58" text-anchor="end">' + (vi ? "2 câu mỗi giây" : "2 in a second") + "</text>");
      for (k = 0; k < Math.ceil(m.queue / 10 - 1e-9); k++) out.push('<circle cx="' + (386 - 11 * (k % 6)) + '" cy="' + (136 - 13 * Math.floor(k / 6)) + '" r="4.4" fill="#1D4ED8" stroke="currentColor" stroke-width="0.6"/>');
      out.push('<text class="lab" x="436" y="164" text-anchor="end">' + t.num(m.queue, 0) + (vi ? " sau một phút" : " after a minute") + "</text>");
      out.push('<text class="num" x="436" y="180" text-anchor="end">' + (vi ? "(mỗi chấm là mười)" : "(a dot is ten)") + "</text>");
      return out.join("");
    },
  };
})());
