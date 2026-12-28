/* Q2, chapter 6: one spring with a wavenumber w and a temperature t that the reader chooses. Left the shares of its first levels, right
   its zero-point energy, its heat, -TS and their sum in kJ/mol; see figure.yaml. The colours are those of figs/Q2/_q2_06.py. */
chbFigure("heat-the-spring", (function () {
  var W = 420, H = 260, R = 8.314462618e-3, HCK = 1.438776877, STEP = 0.01196265658;
  var FLY = "#0F6868", TURN = "#B45309", SHAKE = "#7C3AED", BLUE = "#1D4ED8", BASE = 34, HIGH = 178;
  function text(c, x, y, s, anchor, color) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + color + '"' : "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = HCK * v.w / v.t, open = Math.exp(x) - 1, zero = STEP * v.w / 2, heat = STEP * v.w / open;
      var ts = R * v.t * (x / open - Math.log(1 - Math.exp(-x))), sum = zero + heat - ts;
      return { zero: zero, heat: heat, ts: ts, sum: sum, first: 100 * (1 - Math.exp(-x)), say: sum > 0.1 ? "lifts" : sum < -0.1 ? "lowers" : "nothing" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, y, a, up, down, size, tick, k, zero, share = m.first / 100, rest = Math.exp(-HCK * v.w / v.t), bars;
      function n(s) { return (vi ? String(s).replace(".", ",") : String(s)).replace("-", "−"); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 10, 20, vi ? "các mức, phần phân tử" : "levels and shares", "start"));
      for (i = 0; i < 6; i++) {
        y = 206 - 30 * i;
        out.push('<line class="axis" x1="14" y1="' + y + '" x2="62" y2="' + y + '"/>');
        out.push('<rect x="68" y="' + (y - 6) + '" width="' + t.f2(74 * share) + '" height="12" fill="' + SHAKE + '" fill-opacity="0.4" stroke="' + SHAKE + '" stroke-width="1"/>');
        out.push(text("num", 73 + 74 * share, y + 4, n((100 * share).toFixed(0)) + " %", "start", SHAKE));
        share *= rest;
      }
      out.push(text("num", 14, 232, (vi ? "một bậc = " : "one step = ") + v.w + " cm⁻¹", "start"));
      bars = [[vi ? "điểm không" : "zero point", m.zero, SHAKE], [vi ? "nhiệt" : "heat", m.heat, TURN], ["−TS", -m.ts, BLUE], [vi ? "tổng" : "together", m.sum, FLY]];
      up = Math.max(m.zero, m.heat, m.sum, 0.5);
      down = Math.max(m.ts, -m.sum, 0.5);
      k = HIGH / (1.25 * (up + down));
      zero = BASE + 1.12 * up * k + 8;
      size = up + down;
      tick = size > 25 ? 10 : size > 12 ? 5 : size > 5 ? 2 : 1;
      out.push(text("lab", 190, 20, vi ? "phần góp, kJ/mol" : "what it adds, in kJ/mol", "start"));
      for (y = -tick * Math.floor(1.08 * down / tick); y <= 1.08 * up; y += tick) {
        out.push('<line class="axis" x1="212" y1="' + t.f2(zero - k * y) + '" x2="216" y2="' + t.f2(zero - k * y) + '"/>');
        out.push(text("num", 209, zero - k * y + 4, n(y), "end"));
      }
      out.push('<line class="axis" x1="216" y1="' + (BASE - 2) + '" x2="216" y2="226"/>');
      out.push('<line class="axis" x1="216" y1="' + t.f2(zero) + '" x2="414" y2="' + t.f2(zero) + '"/>');
      for (i = 0; i < 4; i++) {
        a = [226, 280, 326, 372][i];
        y = k * bars[i][1];
        out.push('<rect x="' + a + '" y="' + t.f2(zero - Math.max(y, 0)) + '" width="34" height="' + t.f2(Math.abs(y)) + '" fill="' + bars[i][2] + '" fill-opacity="0.4" stroke="' + bars[i][2] + '" stroke-width="1"/>');
        out.push(text("num", a + 17, y >= 0 ? zero - y - 5 : zero - y + 13, n(bars[i][1].toFixed(2)), "middle", bars[i][2]));
        out.push(text("num", a + 17, 248, bars[i][0], "middle", bars[i][2]));
      }
      return out.join("");
    }
  };
})());
