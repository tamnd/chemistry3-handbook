/* A2, chapter 14: three slips with hints for the first case, and what each of them does to the ring on your paper. The words of a hint
   stand below the figure. The still picture is figs/A2/a2-14-peel-the-hints.py. */
chbFigure("peel-the-hints", (function () {
  var W = 420, H = 270, GREY = "#6B7280", BLUE = "#1D4ED8", INK = ["#0F6868", "#B45309", "#BE123C"], SAY = ["none", "where", "means", "joins"];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { ways: v.hint < 2 ? 10 : 1, strokes: v.hint, say: SAY[v.hint] }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cx = 300, cy = 128, r = 50, path = "";
      function text(x, y, s, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function comb(x, y, step, high, colour) {
        return '<path d="M' + (x - step / 2) + " " + y + "v-" + high + "m" + step + " " + high + "v-" + high + '" fill="none" stroke="' + colour + '" stroke-width="3"/>';
      }
      for (var k = 0; k < 3; k++) {                  // the slips: a closed one shows its number, an open one its sign
        var y = 16 + 80 * k, seen = v.hint > k;
        out.push('<path d="M14 ' + y + "h150l16 16v52h-166z" + '" fill="' + (seen ? INK[k] : GREY) + '" fill-opacity="' + (seen ? 0.12 : 0.05) + '" stroke="' + (seen ? INK[k] : GREY) + '" stroke-width="' +
          (v.hint === k + 1 ? 2.6 : 1) + '"/>');
        text(32, y + 40, k + 1, 18, seen ? INK[k] : GREY);
        if (!seen) { text(104, y + 42, "?", 24, GREY); continue; }
        if (k === 0) { out.push(comb(80, y + 54, 26, 34, INK[0])); text(134, y + 42, "8 Hz ?", 16); }
        if (k === 1) { text(104, y + 42, "H | H", 20); out.push('<path d="M76 ' + (y + 20) + "l56 32m0 -32l-56 32" + '" fill="none" stroke="' + INK[2] + '" stroke-width="2"/>'); }
        if (k === 2) { text(104, y + 42, "1, 3, 5", 20); }
      }
      for (k = 0; k < 6; k++) {                      // the ring on your paper
        var a = Math.PI * k / 3, b = Math.PI * (k + 1) / 3, p = [Math.sin(a), -Math.cos(a)], q = [Math.sin(b), -Math.cos(b)];
        path += "M" + t.f2(cx + r * p[0]) + " " + t.f2(cy + r * p[1]) + "L" + t.f2(cx + r * q[0]) + " " + t.f2(cy + r * q[1]);
        if (k % 2 === 0) {
          var f = 0.8 * r, u = [cx + f * p[0], cy + f * p[1]], z = [cx + f * q[0], cy + f * q[1]];
          path += "M" + t.f2(u[0] + 0.12 * (z[0] - u[0])) + " " + t.f2(u[1] + 0.12 * (z[1] - u[1])) + "L" + t.f2(z[0] - 0.12 * (z[0] - u[0])) + " " + t.f2(z[1] - 0.12 * (z[1] - u[1]));
        }
        var free = k % 2 === 1, known = v.hint >= 2;
        path += "M" + t.f2(cx + r * p[0]) + " " + t.f2(cy + r * p[1]) + "L" + t.f2(cx + 1.32 * r * p[0]) + " " + t.f2(cy + 1.32 * r * p[1]);
        var word = !known ? "?" : free ? "H" : v.hint < 3 ? "X" : { 0: "O-CO-CH₃", 2: "OH", 4: "CH₃" }[k];
        text(cx + 1.62 * r * p[0], cy + 1.56 * r * p[1] + 5, word, 15, !known ? GREY : free ? BLUE : v.hint < 3 ? INK[1] : null);
      }
      out.push('<path class="line" d="' + path + '"/>');
      for (k = 0; k < v.hint; k++) { out.push('<path d="M' + (284 + 12 * k) + ' 262l5 -20" class="line"/>'); }
      return out.join("");
    },
  };
})());
