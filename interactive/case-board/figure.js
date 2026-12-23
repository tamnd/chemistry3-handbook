/* A2, chapter 14: the board of the first case. Four pieces appear in steps 3 and 4, ten patterns on the ring in step 5, and in step 6 the
   missing comb strikes out all patterns with two hydrogen atoms side by side. The still picture is figs/A2/a2-14-case-board.py. */
chbFigure("case-board", (function () {
  var W = 420, H = 322, CROSS = "#BE123C", GREY = "#6B7280", GREEN = "#0F6868", INK = { A: "#C2410C", H: "#1D4ED8", M: "#0F6868" };
  var SAY = ["one", "two", "three", "four", "five", "six", "seven"];
  // the piece, its atoms, the step that finds it, the place and the width of its card, its colour
  var PIECES = [["HO-", 2, 3, 116, 56, INK.H], ["A = CH₃CO-O-", 7, 3, 178, 92, INK.A], ["C₆H₃", 9, 4, 276, 62, "#B45309"], ["CH₃-", 4, 4, 344, 62, INK.M]];
  // the places of the three groups, from 0 at the top of the ring and with the clock
  var TEN = [];
  [[[0, 1, 2], "AHM HAM AMH"], [[0, 1, 3], "AHM HAM AMH MAH HMA MHA"], [[0, 2, 4], "AHM"]].forEach(function (p) {
    p[1].split(" ").forEach(function (w) { TEN.push({ at: p[0], who: w }); });
  });

  function side(d) {                                 // are two free corners of the ring neighbours?
    for (var k = 0; k < 6; k++) { if (d.at.indexOf(k) < 0 && d.at.indexOf((k + 1) % 6) < 0) { return true; } }
    return false;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var found = PIECES.reduce(function (s, p) { return s + (v.step >= p[2] ? p[1] : 0); }, 0);
      var left = v.step < 5 ? 0 : TEN.filter(function (d) { return v.step < 6 || !side(d); }).length;
      return { open: 22 - found, left: left, say: SAY[v.step - 1] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      function card(x, y, w, h, colour, fill, wide) {
        out.push('<rect x="' + t.f2(x) + '" y="' + t.f2(y) + '" width="' + t.f2(w) + '" height="' + t.f2(h) + '" rx="5" fill="' + colour + '" fill-opacity="' + fill + '" stroke="' + colour +
          '" stroke-width="' + wide + '"/>');
      }
      for (var k = 1; k <= 7; k++) {
        out.push('<circle cx="' + (30 + 60 * (k - 1)) + '" cy="20" r="11" fill="#B45309" fill-opacity="' + (k <= v.step ? 0.3 : 0.03) + '" stroke="' + (k <= v.step ? "#B45309" : GREY) + '" stroke-width="' +
          (k === v.step ? 2.6 : 1) + '"/>');
        text(30 + 60 * (k - 1), 24.5, k, 13);
      }
      card(8, 42, 102, 32, "#B45309", 0.12, 1.4);
      text(59, 63, v.step > 1 ? "C₉H₁₀O₃, D = 5" : "C₉H₁₀O₃", v.step > 1 ? 12 : 14);
      PIECES.forEach(function (p) {
        var seen = v.step >= p[2];
        card(p[3], 42, p[4], 32, seen ? p[5] : GREY, seen ? 0.12 : 0.02, seen ? 1.6 : 0.8);
        text(p[3] + p[4] / 2, 63, seen ? p[0] : "?", seen && p[1] === 7 ? 11.5 : 14, seen ? p[5] : GREY);
      });
      TEN.forEach(function (d, i) {
        var x = 8 + 81.2 * (i % 5), y = 86 + 117 * Math.floor(i / 5), w = 77, h = 111, cx = x + w / 2, cy = y + 56, r = 17;
        if (v.step < 5) { card(x, y, w, h, GREY, 0.02, 0.6); return; }
        var gone = v.step >= 6 && side(d), last = v.step >= 6 && !gone, path = "";
        card(x, y, w, h, last ? GREEN : GREY, gone ? 0.22 : last ? 0.12 : 0.02, last ? 2.6 : 1);
        for (var k = 0; k < 6; k++) {
          var a = Math.PI * k / 3, b = Math.PI * (k + 1) / 3;
          var p = [cx + r * Math.sin(a), cy - r * Math.cos(a)], q = [cx + r * Math.sin(b), cy - r * Math.cos(b)];
          path += "M" + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]);
          if (k % 2 === 0) {
            var u = [cx + 0.78 * (p[0] - cx), cy + 0.78 * (p[1] - cy)], z = [cx + 0.78 * (q[0] - cx), cy + 0.78 * (q[1] - cy)];
            path += "M" + t.f2(u[0] + 0.12 * (z[0] - u[0])) + " " + t.f2(u[1] + 0.12 * (z[1] - u[1])) + "L" + t.f2(z[0] - 0.12 * (z[0] - u[0])) + " " + t.f2(z[1] - 0.12 * (z[1] - u[1]));
          }
          var who = d.at.indexOf(k);
          if (who >= 0) {
            var c = d.who.charAt(who), ink = gone ? GREY : INK[c];
            path += "M" + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(cx + 24 * Math.sin(a)) + " " + t.f2(cy - 24 * Math.cos(a));
            var mx = cx + 29.5 * Math.sin(a), my = cy - 32 * Math.cos(a);
            text(mx, my + 4.5, { A: "A", H: "OH", M: "CH₃" }[c], 11, ink);
          }
        }
        out.push('<path class="line"' + (gone ? ' style="stroke:' + GREY + '"' : "") + ' d="' + path + '"/>');
        if (gone) { out.push('<path d="M' + t.f2(x + 4) + " " + t.f2(y + 4) + "l" + (w - 8) + " " + (h - 8) + '" fill="none" stroke="' + CROSS + '" stroke-width="1.6" stroke-linecap="round"/>'); }
      });
      return out.join("");
    },
  };
})());
