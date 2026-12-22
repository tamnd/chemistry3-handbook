/* S13, chapter 10: the reader orders three atoms by size, and then the circles show the measured radii; see figure.yaml.
   The still picture is figs/S13/s13-10-order-the-circles.py. */
chbFigure("order-the-circles", (function () {
  var W = 400, H = 200, CLOUD = "#8FA3B0", GOOD = "#0F6868", BAD = "#B3471B";
  var SETS = [[["Cl", 102], ["K", 203], ["Na", 166]], [["Mg", 141], ["S", 105], ["Al", 121]], [["Cl", 102], ["F", 57], ["Br", 120]],
    [["Li", 128], ["Al", 121], ["K", 203]], [["Ca", 176], ["Be", 96], ["O", 66]]];
  var ORDERS = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var three = ORDERS[v.order - 1].map(function (i) { return SETS[v.set - 1][i]; }), n = 0;
      if (three[0][1] > three[1][1]) n++;
      if (three[1][1] > three[2][1]) n++;
      if (three[0][1] > three[2][1]) n++;
      return { three: three, pairs: v.look ? n : 0, say: !v.look ? "hidden" : v.set === 4 && v.order === 6 ? "almost" : n < 3 ? "wrong" : v.set === 4 ? "unsure" : "right" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", words = vi ? ["lớn nhất", "ở giữa", "nhỏ nhất"] : ["largest", "middle", "smallest"], i, x, ok;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 3; i++) {
        x = 72 + 128 * i;
        if (v.look) {
          out.push('<circle cx="' + x + '" cy="80" r="' + t.f2(0.29 * m.three[i][1]) + '" fill-opacity="0.5" ' + ink("fill", CLOUD) + "/>");
          out.push(text("num", x, 158, m.three[i][1] + " pm"));
          if (i < 2) {
            ok = m.three[i][1] > m.three[i + 1][1];
            out.push('<text x="' + (x + 64) + '" y="162" text-anchor="middle" font-size="20" ' + ink("fill", ok ? GOOD : BAD) + ">" + (ok ? "&gt;" : "&lt;") + "</text>");
          }
        } else {
          out.push('<rect x="' + (x - 34) + '" y="40" width="68" height="80" fill="none" stroke-dasharray="5 4" stroke-width="1.5" ' + ink("stroke", CLOUD) + "/>");
        }
        out.push(text("lab", x, 85, m.three[i][0]));
        out.push(text("num", x, 186, words[i]));
      }
      return out.join("");
    },
  };
})());
