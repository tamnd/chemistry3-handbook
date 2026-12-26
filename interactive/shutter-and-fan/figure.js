/* F7, chapter 14: a still picture of a fan, for the time of the shutter that you choose; see figure.yaml. */
chbFigure("shutter-and-fan", (function () {
  var W = 440, H = 280, CX = 220, CY = 140;                      // the fan turns 20 times in a second, and the blades cover a third of the circle

  function covered(a, way, P) {                                 // the part of the time in which a blade lies over the angle a
    var k, sum = 0, from = a - way, lo, hi;                     // a blade begins at 0, P, 2P ... and moves on by way
    for (k = Math.floor(from / P) - 1; k <= Math.ceil(a / P); k++) {
      lo = Math.max(from, k * P);
      hi = Math.min(a, k * P + P / 3);
      if (hi > lo) sum += hi - lo;
    }
    return sum / way;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var way = 7.2 * v.time, P = 360 / v.blades, k = Math.floor(way / P + 1e-9), r = Math.max(0, way - k * P);
      var uneven = 100 * (Math.min(r, P / 3) - Math.max(0, r - 2 * P / 3)) / way;
      return { way: way, uneven: uneven, say: uneven < 3 ? "disc" : way <= 11 ? "blades" : "shade" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', way = 7.2 * v.time, P = 360 / v.blades, a, b, i, shades = [];
      for (i = 0; i < 9; i++) {
        out += '<line x1="80" x2="360" y1="' + (20 + 30 * i) + '" y2="' + (20 + 30 * i) + '" stroke="#CBD5E1"/>';
        for (a = 0; a < 5 && i < 8; a++) out += '<line x1="' + (100 + 56 * a + 28 * (i % 2)) + '" x2="' + (100 + 56 * a + 28 * (i % 2)) + '" y1="' + (20 + 30 * i) + '" y2="' + (50 + 30 * i) + '" stroke="#CBD5E1"/>';
      }
      for (i = 0; i < 180; i++) shades.push(Math.round(50 * covered(2 * i + 1, way, P)) / 50);
      function at(d, r) { return t.f2(CX + r * Math.cos(d * Math.PI / 180)) + " " + t.f2(CY - r * Math.sin(d * Math.PI / 180)); }
      for (a = 0; a < 180; a = b) {
        for (b = a; b < 180 && b < a + 60 && shades[b] === shades[a]; b++) continue;
        if (shades[a]) out += '<path fill="#1F2937" fill-opacity="' + t.f2(0.8 * shades[a]) + '" d="M' + at(2 * a, 18) + "L" + at(2 * a, 112) + "A112 112 0 0 0 " + at(2 * b, 112) + "L" + at(2 * b, 18) + "A18 18 0 0 1 " + at(2 * a, 18) + 'Z"/>';
      }
      return out + '<circle cx="220" cy="140" r="124" fill="none" stroke="#475569" stroke-width="4"/><circle cx="220" cy="140" r="19" fill="#475569"/>';
    },
  };
})());
