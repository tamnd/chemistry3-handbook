/* O2, chapter 10: two groups on benzene in either order. The still twin is figs/O2/o2-10-which-first.py. The list has four pairs and no free choice. */
chbFigure("which-first", (function () {
  var W = 420, H = 190, B = 21, D = Math.PI / 180, BLUE = "#1D4ED8", BROWN = "#B45309", RED = "#C30503", CROSS = "#BE123C";
  var NAME = { Br: "Br", S: "SO\u2083H", T: "tert-butyl", Z: "benzoyl" }, HUE = { Br: BLUE, S: BROWN, T: BLUE, Z: BROWN };
  // the two groups in the order of the label, and how each one sends the second group: the places between them
  var PAIRS = [["Br", "Z"], ["Br", "S"], ["T", "Br"], ["T", "Z"]], SENDS = { Br: 3, T: 3, S: 2, Z: 2 };

  function steps(v) { var p = PAIRS[v.pair - 1]; return v.order === 1 ? p : [p[1], p[0]]; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = steps(v), stop = s[0] === "Z" && s[1] === "T", apart = stop ? 0 : SENDS[s[0]];
      return { works: stop ? 1 : 2, apart: apart, say: stop ? "stop" : apart === 2 ? "meta" : SENDS[s[1]] === 3 ? "same" : "para" };
    },
    draw: function (v, m, t) {
      var s = steps(v), vi = t.lang === "vi", f = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function line(p, q, hex, w) {
        out.push('<line x1="' + f(p[0]) + '" y1="' + f(p[1]) + '" x2="' + f(q[0]) + '" y2="' + f(q[1]) + '" stroke-linecap="round" stroke-width="' + (w || 1.6) + '" ' + (hex ? ink("stroke", hex) : 'stroke="currentColor"') + "/>");
      }
      function text(x, y, w, hex, size, anchor) {
        out.push('<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + size + "px;") : 'style="font-size:' + size + 'px"') + ">" + w + "</text>");
      }
      function corner(o, k, r) { var a = 60 * (k - 1) * D; return [o[0] + r * Math.sin(a), o[1] - r * Math.cos(a)]; }
      function ring(o, hex) {
        for (var k = 1; k < 7; k++) line(corner(o, k, B), corner(o, k + 1, B), hex);
        [1, 3, 5].forEach(function (k) {
          var a = corner(o, k, B - 4.5), b = corner(o, k + 1, B - 4.5);
          line([0.9 * a[0] + 0.1 * b[0], 0.9 * a[1] + 0.1 * b[1]], [0.1 * a[0] + 0.9 * b[0], 0.1 * a[1] + 0.9 * b[1]], hex);
        });
      }
      function group(o, k, g) {                                         // the group g at the place k: 1 up, 3 right and down, 4 down
        var p = corner(o, k, B), q = corner(o, k, B + 20), down = k === 4 ? 1 : -1, hex = HUE[g];
        if (g === "T") {
          line(p, q, hex);
          line(q, [q[0], q[1] + down * 15], hex);
          line(q, [q[0] - 15, q[1] + down * 5], hex);
          line(q, [q[0] + 15, q[1] + down * 5], hex);
        } else if (g === "Z") {
          line(p, q, hex);
          line([q[0] - 1.2, q[1] - 2], [q[0] - 13, q[1] - 8.8], hex);
          line([q[0] + 1.2, q[1] + 2], [q[0] - 11, q[1] - 5], hex);
          text(q[0] - 19, q[1] - 7, "O", RED, 14);
          var c = [q[0] + 2 * B * Math.sin(60 * D), q[1] - B];
          line(q, corner(c, 5, B), hex);
          ring(c, hex);
        } else {
          line(p, corner(o, k, B + 11), hex);
          if (k === 1) text(q[0] - (g === "Br" ? 9 : 5), q[1] + 3, NAME[g], hex, 15, "start");
          else if (k === 4) text(q[0] - 5, q[1] + 6, NAME[g], hex, 15, "start");
          else text(corner(o, k, B + 12)[0] + 1, q[1] + 3, NAME[g], hex, 15, "start");
        }
      }
      function arrow(x, w, words, dead) {
        out.push('<path class="axis" d="M' + x + " 110H" + (x + w) + "M" + (x + w - 6) + " 106L" + (x + w) + " 110L" + (x + w - 6) + ' 114"' + (dead ? ' stroke-dasharray="4 3"' : "") + "/>");
        text(x + w / 2, 102, words, "", 13);
      }
      ring([30, 110]);
      arrow(60, 64, NAME[s[0]]);
      ring([160, 110]);
      group([160, 110], 1, s[0]);
      arrow(212, 68, NAME[s[1]], m.works === 1);
      if (m.works === 1) {
        line([300, 100], [320, 120], CROSS, 3.2);
        line([320, 100], [300, 120], CROSS, 3.2);
        text(332, 115, vi ? "dừng lại" : "stop", "", 15, "start");
      } else {
        // the group that sends to meta, or else the larger one, is drawn on top
        var rank = { Br: 0, T: 1, S: 2, Z: 3 }, top = rank[s[0]] > rank[s[1]] ? s[0] : s[1], other = top === s[0] ? s[1] : s[0];
        ring([325, 110]);
        group([325, 110], 1, top);
        group([325, 110], m.apart === 3 ? 4 : 3, other);
        text(325, 184, m.apart === 3 ? (vi ? "đối diện" : "opposite") : (vi ? "cách nhau hai vị trí" : "two places apart"), "", 13);
      }
      return out.join("");
    },
  };
})());
