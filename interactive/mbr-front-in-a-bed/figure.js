/* T2, chapter 12: a front that keeps its shape in a bed of 2 m and walks 0.18 m in a day. Above the gas along the bed, below the exit against the time. */
chbFigure("mbr-front-in-a-bed", (function () {
  var W = 440, H = 280, X = 40, WIDE = 380, LONG = 2, SPEED = 0.18, LAST = 15;

  function front(x, mid, width) {
    var s = (x - mid) / width;
    return s <= -0.5 ? 1 : s >= 0.5 ? 0 : 0.5 * (1 - Math.sin(Math.PI * s));
  }
  function up(share) { return 108 - 76 * share; }
  function low(share) { return 236 - 76 * share; }
  function clean(x, vi) { return vi ? String(x).replace(".", ",") : String(x); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mid = SPEED * v.time, first = (LONG - v.width / 2) / SPEED, exit = 100 * front(LONG, mid, v.width);
      return {
        first: first, used: 100 * (1 - v.width / (2 * LONG)), exit: exit,
        say: v.time <= first ? "inside" : exit >= 100 ? "gone" : "through",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, a = [], b = [], mid = SPEED * v.time;
      for (k = 0; k <= 100; k++) {
        a.push(t.f2(X + WIDE * k / 100) + " " + t.f2(up(front(LONG * k / 100, mid, v.width))));
      }
      for (k = 0; k <= 150; k++) {
        b.push(t.f2(X + WIDE * k / 150) + " " + t.f2(low(front(LONG, SPEED * LAST * k / 150, v.width))));
      }
      out.push('<path class="fill-soft" d="M' + X + " " + up(0) + "L" + a.join("L") + "L" + (X + WIDE) + " " + up(0) + 'Z"/>');
      for (k = 0; k <= 4; k++) {
        x = X + WIDE * k / 4;
        out.push('<line class="grid" x1="' + x + '" y1="' + up(1) + '" x2="' + x + '" y2="' + up(0) + '"/>');
        out.push('<text class="num" x="' + x + '" y="' + (up(0) + 13) + '" text-anchor="middle">' + clean(k / 2, vi) + "</text>");
      }
      for (k = 0; k <= LAST; k += 3) {
        x = X + WIDE * k / LAST;
        out.push('<line class="grid" x1="' + x + '" y1="' + low(1) + '" x2="' + x + '" y2="' + low(0) + '"/>');
        out.push('<text class="num" x="' + x + '" y="' + (low(0) + 13) + '" text-anchor="middle">' + k + "</text>");
      }
      [up, low].forEach(function (f) {
        out.push('<line class="axis" x1="' + X + '" y1="' + f(0) + '" x2="' + (X + WIDE) + '" y2="' + f(0) + '"/>');
        out.push('<line class="axis" x1="' + X + '" y1="' + f(1) + '" x2="' + X + '" y2="' + f(0) + '"/>');
        out.push('<text class="num" x="' + (X - 6) + '" y="' + (f(0) + 3) + '" text-anchor="end">0</text>');
        out.push('<text class="num" x="' + (X - 6) + '" y="' + (f(1) + 4) + '" text-anchor="end">1</text>');
      });
      out.push('<path class="path" d="M' + a.join("L") + '"/>');
      out.push('<path class="line" d="M' + b.join("L") + '"/>');
      x = X + WIDE * v.time / LAST;
      out.push('<line class="ref" x1="' + t.f2(x) + '" y1="' + low(1) + '" x2="' + t.f2(x) + '" y2="' + low(0) + '"/>');
      out.push('<circle class="dot-a" r="4.5" cx="' + (X + WIDE) + '" cy="' + t.f2(up(m.exit / 100)) + '"/>');
      out.push('<circle class="dot-a" r="4.5" cx="' + t.f2(x) + '" cy="' + t.f2(low(m.exit / 100)) + '"/>');
      out.push('<text class="lab" x="' + X + '" y="20" text-anchor="start">' + (vi ? "khí trong tầng hạt, so với đầu vào" : "gas in the bed, as a share of the entry") + "</text>");
      out.push('<text class="lab" x="' + (X + WIDE / 2) + '" y="134" text-anchor="middle">' + (vi ? "vị trí, m" : "place, m") + "</text>");
      out.push('<text class="lab" x="' + X + '" y="152" text-anchor="start">' + (vi ? "khí ở đầu ra" : "gas at the exit") + "</text>");
      out.push('<text class="lab" x="' + (X + WIDE / 2) + '" y="264" text-anchor="middle">' + (vi ? "thời gian, ngày" : "time, days") + "</text>");
      return out.join("");
    },
  };
})());
