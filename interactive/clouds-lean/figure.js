/* P1, chapter 14: two atoms without charge side by side. The reader moves the cloud of the left one. The cloud of the right
   one follows: its lean goes with the cube of one over the distance, and the energy of the pull with the product of the two
   leans over the cube once more. The leans are drawn far too large. The accent is the force. */
chbFigure("clouds-lean", (function () {
  var W = 400, H = 150, Y = 82, R = 40, FAR = 105, LEAN = 11;
  function f2(x) { return Math.round(100 * x) / 100; }
  function sign(x, s) { return '<text class="lab" x="' + f2(x) + '" y="' + (Y + 5) + '" text-anchor="middle">' + s + "</text>"; }
  function atom(out, x, lean) {
    var shift = LEAN * lean;
    out.push('<circle cx="' + f2(x + shift) + '" cy="' + Y + '" r="' + R + '" fill="currentColor" fill-opacity="0.16" stroke="currentColor"/>');
    out.push('<circle cx="' + f2(x) + '" cy="' + Y + '" r="4" fill="currentColor"/>');
    if (Math.abs(lean) < 0.1) return;
    var k = lean > 0 ? 1 : -1;
    out.push(sign(x + shift + k * 28, "−"), sign(x - k * 18, "+"));
  }
  function arrow(out, x, long) {
    var k = long > 0 ? 1 : -1, y = 26;
    if (Math.abs(long) < 1.5) return;
    out.push('<path class="force" d="M' + f2(x) + "," + y + " h" + f2(long) + '"/>');
    if (Math.abs(long) > 6) out.push('<path class="force" d="M' + f2(x + long - 5 * k) + "," + (y - 4) + " l" + 5 * k + ",4 l" + -5 * k + ',4"/>');
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fall = Math.pow(v.d, 3);
      return { right: v.s / fall, pull: v.s * v.s / 100 / (fall * fall), say: v.s < 0 ? "left" : v.s > 0 ? "right" : "even" };
    },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], half = FAR * v.d / 2;
      atom(out, W / 2 - half, v.s / 100);
      atom(out, W / 2 + half, m.right / 100);
      arrow(out, W / 2 - half, 0.45 * m.pull);
      arrow(out, W / 2 + half, -0.45 * m.pull);
      return out.join("");
    },
  };
})());
