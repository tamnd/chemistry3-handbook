/* A2, chapter 4: one cut through the chain of hexane, and its two ions in the measured spectrum. See figure.yaml. */
chbFigure("break-slider", (function () {
  var W = 460, H = 330, ION = "#B45309", LOST = "#BE123C", X0 = 22, K = 4.7, BASE = 282, TALL = 150;
  var PEAKS = [[27, 22], [28, 5], [29, 34], [39, 13], [41, 77], [42, 31], [43, 59], [55, 8], [56, 74], [57, 100], [58, 5], [71, 6], [86, 23]];
  var GROUPS = ["CH₃", "CH₂", "CH₂", "CH₂", "CH₂", "CH₃"], SAYS = ["", "end", "second", "middle", "second", "end"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, hex) { return '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, style) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + style + '"/>'; }
  function x(m) { return X0 + K * m; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var left = 1 + 14 * v.cut; return { left: left, right: 86 - left, say: SAYS[v.cut] }; },
    draw: function (v, m) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], at = 0, n, wide, gap, a;
      for (n = 0; n < 6; n++) {                                        // the chain lies along the axis, each group as wide as its mass
        wide = n % 5 ? 14 : 15; gap = n < v.cut ? 0 : 12; a = x(at) + gap;
        out.push('<rect x="' + (a + 2).toFixed(1) + '" y="22" width="' + (K * wide - 4).toFixed(1) + '" height="30" rx="5" style="fill:none;stroke-width:1.4;stroke:var(--ink, #1a1a1a)"/>', word(a + K * wide / 2, 42, GROUPS[n]));
        at += wide;
      }
      a = x(m.left) + 6;
      out.push(line(a, 12, a, 64, ink("stroke", LOST) + ";stroke-width:2.4;stroke-dasharray:5 3"));
      out.push(word((x(0) + a) / 2, 74, String(m.left)), word((a + x(86) + 12) / 2, 74, String(m.right)));
      PEAKS.forEach(function (p) {
        var lit = p[0] === m.left || p[0] === m.right, y = BASE - TALL * p[1] / 100;
        out.push(line(x(p[0]), BASE, x(p[0]), y, "stroke-width:" + (lit ? 5 : 3.4) + ";" + (lit ? ink("stroke", ION) : "stroke:#6B7280;stroke-opacity:0.6")));
        if (lit) out.push(word(x(p[0]) + (p[0] === 43 ? 26 : 0), p[0] === 43 ? y + 4 : y - 7, p[0] + " (" + p[1] + ")", ION));
      });
      if (m.left === 15 || m.right === 15) out.push(line(x(15), BASE, x(15), BASE - 34, "stroke:#6B7280;stroke-width:1.4;stroke-dasharray:3 3"), word(x(15), BASE - 40, "15 ?"));
      out.push(line(x(0), BASE, x(92), BASE, "stroke:var(--ink, #1a1a1a);stroke-width:1.2"));
      for (n = 0; n < 91; n += 10) out.push(line(x(n), BASE, x(n), BASE + 5, "stroke:var(--ink, #1a1a1a);stroke-width:1.2"), word(x(n), BASE + 20, String(n)));
      out.push('<text class="lab" text-anchor="middle" x="' + x(46).toFixed(1) + '" y="' + (BASE + 40) + '" font-style="italic">m/z</text>');
      return out.join("");
    }
  };
})());
