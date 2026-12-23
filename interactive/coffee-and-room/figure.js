/* P3, chapter 4: 250 g of coffee come to the temperature of the room. Left: the entropy of the coffee and of the room. Right: their sum against the temperature at the start.
   See figure.yaml. */
chbFigure("coffee-and-room", (function () {
  var W = 440, H = 225, C = 1045, ZERO = 273.15, HEAT = "#BE123C", COLD = "#0E7490", SUM = "#86198F", INK = "#5A6470";
  var WORDS = { en: ["coffee", "room", "J/K", "sum, J/K", "coffee at the start, °C"], vi: ["cà phê", "phòng", "J/K", "tổng, J/K", "cà phê lúc đầu, °C"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function both(start, room) { var t = start + ZERO, r = room + ZERO; return [C * Math.log(r / t), C * (t - r) / r]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = both(v.start, v.room);
      return { coffee: s[0], room_: s[1], sum: s[0] + s[1], say: v.start === v.room ? "rest" : v.start > v.room ? "hot" : "cold" };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, o = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s, d = "", mid = 108;
      function x(c) { return 236 + 186 * c / 100; }
      function y(e) { return 180 - 146 * e / 50; }
      function text(px, py, a, how) { o.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="' + (how || "middle") + '">' + a + "</text>"); }
      [[m.coffee, HEAT, 60, w[0]], [m.room_, COLD, 128, w[1]]].forEach(function (r) {
        var h = 78 * r[0] / 360;
        o.push('<rect x="' + (r[2] - 24) + '" y="' + (h > 0 ? mid - h : mid).toFixed(1) + '" width="48" height="' + Math.abs(h).toFixed(1) + '" stroke-width="1" style="' + ink("fill", r[1], 45) + ";" + ink("stroke", r[1]) + '"/>');
        text(r[2], (h < 0 ? mid - h + 15 : mid - h - 6).toFixed(1), (r[0] > 0.05 ? "+" : "") + t.num(r[0], 1));
        text(r[2], 216, r[3]);
      });
      o.push('<line x1="24" x2="166" y1="' + mid + '" y2="' + mid + '" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      text(24, 17, w[2], "start");
      for (k = 0; k <= 50; k += 10) {
        o.push('<line x1="236" x2="422" y1="' + y(k) + '" y2="' + y(k) + '" stroke-width="' + (k ? 0.6 : 1.4) + '" style="' + ink("stroke", INK) + '"/>');
        text(230, y(k) + 4, k, "end");
      }
      for (k = 0; k <= 100; k += 20) text(x(k), 196, k);
      for (k = 0; k <= 100; k++) { s = both(k, v.room); d += (k ? "L" : "M") + x(k).toFixed(1) + " " + y(s[0] + s[1]).toFixed(1); }
      o.push('<path d="' + d + '" fill="none" stroke-width="2.4" style="' + ink("stroke", SUM) + '"/>');
      o.push('<circle cx="' + x(v.start).toFixed(1) + '" cy="' + y(m.sum).toFixed(1) + '" r="6" stroke-width="2" style="' + ink("fill", SUM, 35) + ";" + ink("stroke", SUM) + '"/>');
      text(206, 17, w[3], "start"); text(329, 216, w[4]);
      return o.join("");
    },
  };
})());
