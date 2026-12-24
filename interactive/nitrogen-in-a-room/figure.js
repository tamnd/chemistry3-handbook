/* F2, chapter 11: liquid nitrogen becomes a gas in a closed room. Careful way: the gas pushes fresh air out first, then it mixes with the rest. */
chbFigure("nitrogen-in-a-room", (function () {
  var W = 440, H = 300, GAS = 806.1 / 28.0134 * 8.314462618 * 293.15 / 101325, ROOMS = [4, 10, 20, 40, 60, 100], BLUE = "#3357A8", RED = "#C0392B";
  var LEFT = 24, FLOOR = 262, TX = 316, TOP = 34, FOOT = 262;

  function ty(p) { return FOOT - (FOOT - TOP) * p / 25; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var room = ROOMS[v.room - 1], gas = GAS * v.litres, o = 20.9 * Math.max(0, 1 - gas / room);
      return { size: room, gas: gas, oxygen: o, say: o >= 19.5 ? "usual" : o >= 14 ? "low" : o >= 10 ? "tired" : "faint" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], s = 46 * Math.pow(m.size, 1 / 3), high = Math.min(210, s), wide = Math.min(236, s * s / high), share = Math.min(1, m.gas / m.size), k, q, top = FLOOR - high, px, h = 74, colour = m.say === "usual" ? "#3E7D4F" : m.say === "low" ? "#B7791F" : RED;
      /* the room: the share of its air that is new nitrogen is the share of blue dots */
      out.push('<rect x="' + LEFT + '" y="' + t.f2(top) + '" width="' + t.f2(wide) + '" height="' + t.f2(high) + '" fill="#F6F7FA" stroke="#1a1a1a" stroke-width="2"/>');
      for (k = 0; k < 120; k++) {
        q = (k * 0.61803 + 0.13) % 1;
        out.push('<circle cx="' + t.f2(LEFT + 6 + (wide - 12) * ((k * 0.75488 + 0.3) % 1)) + '" cy="' + t.f2(top + 6 + (high - 12) * ((k * 0.56984 + 0.17) % 1)) + '" r="2.6" fill="' + (q < share ? BLUE : RED) + '" fill-opacity="' + (q < share ? 0.75 : 0.35) + '"/>');
      }
      /* a person of 1.7 m, for the size of the room */
      px = LEFT + Math.min(wide - 18, wide * 0.7);
      h = high / Math.pow(m.size, 1 / 3) * 1.55;
      out.push('<circle cx="' + t.f2(px) + '" cy="' + t.f2(FLOOR - 0.9 * h) + '" r="' + t.f2(0.09 * h) + '" fill="#4A4A4A"/>');
      out.push('<path d="M' + t.f2(px) + " " + t.f2(FLOOR - 0.78 * h) + "V" + t.f2(FLOOR - 0.42 * h) + '" stroke="#4A4A4A" stroke-width="' + t.f2(0.22 * h) + '"/>');
      out.push('<path d="M' + t.f2(px - 0.06 * h) + " " + t.f2(FLOOR - 0.45 * h) + "V" + FLOOR + "M" + t.f2(px + 0.06 * h) + " " + t.f2(FLOOR - 0.45 * h) + "V" + FLOOR + '" stroke="#4A4A4A" stroke-width="' + t.f2(0.08 * h) + '"/>');
      out.push('<text class="lab" x="' + LEFT + '" y="284">' + (vi ? "đỏ: không khí, xanh: nitơ thêm vào" : "red: air, blue: added nitrogen") + "</text>");
      /* the scale of oxygen */
      out.push('<rect x="' + TX + '" y="' + t.f2(ty(14)) + '" width="26" height="' + t.f2(ty(10) - ty(14)) + '" fill="#F6E3BC"/>');
      out.push('<rect x="' + TX + '" y="' + t.f2(ty(10)) + '" width="26" height="' + t.f2(FOOT - ty(10)) + '" fill="#EFC5BF"/>');
      out.push('<rect x="' + (TX + 7) + '" y="' + t.f2(ty(m.oxygen)) + '" width="12" height="' + t.f2(FOOT - ty(m.oxygen)) + '" fill="' + colour + '"/>');
      out.push('<rect x="' + TX + '" y="' + TOP + '" width="26" height="' + (FOOT - TOP) + '" fill="none" stroke="#1a1a1a" stroke-width="1.5"/>');
      [[20.9, vi ? "không khí" : "air"], [14, vi ? "mau mệt" : "tired"], [10, vi ? "ngất" : "faint"], [0, ""]].forEach(function (a) {
        out.push('<path d="M' + (TX + 26) + " " + t.f2(ty(a[0])) + 'h6" stroke="#1a1a1a"/><text class="tick" x="' + (TX + 36) + '" y="' + t.f2(ty(a[0]) + 4) + '">' + t.num(a[0], a[0] === 20.9 ? 1 : 0) + (a[1].length > 7 ? '<tspan x="' + (TX + 36) + '" dy="17">' : " ") + a[1] + (a[1].length > 7 ? "</tspan>" : "") + "</text>");
      });
      out.push('<text class="lab" x="' + (TX + 13) + '" y="284" text-anchor="middle">' + (vi ? "% oxygen" : "% oxygen") + "</text>");
      return out.join("");
    },
  };
})());
