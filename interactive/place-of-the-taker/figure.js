/* O2, chapter 11: the nitro group at one of the five free places of a ring with fluorine, and one drawing of the ion. The still twin is
   figs/O2/o2-11-place-of-the-taker.py. The list is closed: one fluorine atom and one nitro group. */
chbFigure("place-of-the-taker", (function () {
  var W = 420, H = 190, B = 27, D = Math.PI / 180, BLUE = "#1D4ED8", GREEN = "#0F6868", BROWN = "#B45309", RED = "#BE123C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function go(p, r, a) { return [p[0] + r * Math.sin(a * D), p[1] - r * Math.cos(a * D)]; }      // r pixels from p, a degrees clockwise from the top

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var meta = v.place % 2 === 1;
      return { drawings: meta ? 3 : 4, taken: meta ? 0 : 1, say: meta ? "apart" : v.place === 4 ? "opposite" : "beside" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], f = t.f2, yes = m.taken === 1;
      function line(p, q, hex, w) {
        out.push('<line x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) + '" y2="' + f(q[1]) + '" stroke-linecap="round" stroke-width="' + (w || 1.6) + '" ' + (hex ? ink("stroke", hex) : 'stroke="currentColor"') + "/>");
      }
      function text(p, s, hex, size) {
        out.push('<text class="lab" x="' + f(p[0]) + '" y="' + f(p[1] + 0.35 * size) + '" text-anchor="middle" ' + (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + size + "px;") : 'style="font-size:' + size + 'px"') + ">" + s + "</text>");
      }
      function sign(p, hex, both) {
        out.push('<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="5.6" fill="none" stroke-width="1.3" ' + ink("stroke", hex) + "/>");
        line([p[0] - 3, p[1]], [p[0] + 3, p[1]], hex, 1.3);
        if (both) line([p[0], p[1] - 3], [p[0], p[1] + 3], hex, 1.3);
      }
      function bond(p, q, two, a, b) {                                 // a and b: the gaps for the letters at p and q
        var n = Math.hypot(q[0] - p[0], q[1] - p[1]), x = (q[0] - p[0]) / n, y = (q[1] - p[1]) / n;
        (two ? [-2, 2] : [0]).forEach(function (s) { line([p[0] + a * x - s * y, p[1] + a * y + s * x], [q[0] - b * x - s * y, q[1] - b * y + s * x]); });
      }
      function ring(c, doubles) {
        for (var k = 0; k < 6; k++) line(go(c, B, 60 * k), go(c, B, 60 * k + 60));
        doubles.forEach(function (d) {
          var p = go(c, B - 5.5, 60 * d - 60), q = go(c, B - 5.5, 60 * d);
          line([p[0] + 0.1 * (q[0] - p[0]), p[1] + 0.1 * (q[1] - p[1])], [q[0] + 0.1 * (p[0] - q[0]), q[1] + 0.1 * (p[1] - q[1])]);
        });
      }
      function nitro(c, place, taken) {
        var a = 60 * (place - 1), p = go(c, B, a), n = go(p, 23, a), o = [go(n, 21, a + 60), go(n, 21, a - 60)];
        bond(p, n, taken, 0, 8);
        bond(n, o[0], !taken, 8, 8);
        bond(n, o[1], false, 8, 8);
        text(n, "N", GREEN, 14);
        text(o[0], "O", GREEN, 14);
        text(o[1], "O", GREEN, 14);
        sign(go(n, 13.5, a + 122), BLUE, true);
        if (taken) sign(go(o[0], 14, a + 60), RED);
        sign(go(o[1], 14, a - 60), RED);
      }
      // Left: the ring, its numbers, and the three places of the minus.
      var side = v.place === 2 || v.place === 6, c = [118, side ? 106 : 90], k;
      ring(c, [1, 3, 5]);
      bond(go(c, B, 0), go(c, B + 24, 0), false, 0, 8);
      text(go(c, B + 24, 0), "F", BROWN, 14);
      nitro(c, v.place, false);
      for (k = 1; k < 7; k++) text(go(c, B - 12.5, 60 * k - 60), String(k), GREY, 9.5);
      for (k = 2; k < 7; k += 2) sign(k === v.place ? go(go(c, B, 60 * k - 60), 13, 60 * k - 60 - 78) : go(c, B + 11, 60 * k - 60), RED);
      // Right: the ion, with the pair in the nitro group or, when this can not be, with the minus on the ring.
      c = [300, side ? 106 : 90];
      out.push('<rect x="212" y="6" width="198" height="178" rx="6" stroke-width="1.6" ' + (yes ? "" : 'stroke-dasharray="5 4" ') + ink("stroke", yes ? GREEN : GREY) + ' fill="' + (yes ? GREEN : GREY) + '" fill-opacity="0.07"/>');
      ring(c, v.place === 2 ? [3, 5] : v.place === 6 ? [2, 4] : [2, 5]);
      var top = go(c, B, 0), nu = go(top, 24, -33), x = go(top, 24, 33);
      line(top, go(top, 14, -33), BLUE, 2.4);
      line(top, go(top, 15, 33));
      text([nu[0] - 3, nu[1]], "Nu", BLUE, 14);
      text(x, "F", BROWN, 14);
      nitro(c, v.place, yes);
      if (!yes) sign(go(c, B + 11, 180), RED);
      var s = [392, 24];
      if (yes) { line([s[0] - 7, s[1]], [s[0] - 2, s[1] + 6], GREEN, 3); line([s[0] - 2, s[1] + 6], [s[0] + 8, s[1] - 7], GREEN, 3); }
      else { line([s[0] - 6, s[1] - 6], [s[0] + 6, s[1] + 6], RED, 3); line([s[0] - 6, s[1] + 6], [s[0] + 6, s[1] - 6], RED, 3); }
      return out.join("");
    },
  };
})());
