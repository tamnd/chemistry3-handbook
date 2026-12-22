/* F3, chapter 2: the mass fraction of a sugar cube of 4 g on a ruler of powers of ten, with a square for the water. */
chbFigure("ppm-ladder", (function () {
  var W = 440, H = 170, X0 = 34, STEP = 47, Y = 118, MARKS = { 2: "%", 3: "‰", 6: "ppm", 9: "ppb" };

  function sup(n) { return "10<tspan dy='-5' font-size='8'>−" + n + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { mass: Math.pow(10, v.k - 3), ppm: 4e6 / Math.pow(10, v.k),
        say: v.k < 3.05 ? "cup" : v.k < 4.55 ? "pot" : v.k < 5.85 ? "bath" : v.k < 7.55 ? "tank" : "pool" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, x, p = v.k - Math.log(4) / Math.LN10;
      out.push('<line class="axis" x1="' + (X0 - 8) + '" y1="' + Y + '" x2="' + (X0 + 8 * STEP + 8) + '" y2="' + Y + '"/>');
      for (n = 1; n <= 9; n++) {
        x = X0 + (n - 1) * STEP;
        out.push('<line class="axis" x1="' + x + '" y1="' + Y + '" x2="' + x + '" y2="' + (Y + 7) + '"/>',
          '<text class="num" x="' + x + '" y="' + (Y + 24) + '" text-anchor="middle">' + sup(n) + "</text>");
        if (MARKS[n]) { out.push('<text class="lab" x="' + x + '" y="' + (Y + 44) + '" text-anchor="middle">' + MARKS[n] + "</text>"); }
      }
      x = X0 + (p - 1) * STEP;
      var h = 10 + 9 * (v.k - 1.6), w = Math.min(h * 1.2, 90), left = Math.max(4, Math.min(W - 4 - w, x - w / 2));
      out.push('<rect class="box" x="' + t.f2(left) + '" y="' + t.f2(Y - 18 - h) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '"/>',
        '<line class="axis" x1="' + t.f2(x) + '" y1="' + (Y - 18) + '" x2="' + t.f2(x) + '" y2="' + Y + '"/>',
        '<circle class="dot-a" cx="' + t.f2(x) + '" cy="' + Y + '" r="5"/>');
      return out.join("");
    },
  };
})());
