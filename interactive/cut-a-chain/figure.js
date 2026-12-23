/* I1, chapter 9: the bill for the cut of a chain of two phosphates by water, in kJ/mol. See figure.yaml. */
chbFigure("cut-a-chain", (function () {
  var W = 440, H = 330, PO = 366.0, OH = 463.460, HEAT = [22.280, 28.137], GREEN = "#0F6868", RED = "#B91C1C", BLUE = "#1D4ED8", Y0 = 296, K = 0.158, MID = 66;
  var MOVE = [PO, OH, -PO, -OH], SAY = ["start", "first", "second", "third", "zero"], FILL = { P: ["#FFA621", "#1F2328", 14], O: ["#C30503", "#FFFFFF", 11], H: ["#FFFFFF", "#1F2328", 8] };

  function sum(k, ion) { return MOVE.slice(0, k).reduce(function (a, b) { return a + b; }, 0) - (k > 4 ? HEAT[ion] : 0); }
  function text(c, x, y, s, anchor, more) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }

  function pieces(k, ion) {                       // the atoms [symbol, x, y] and the bonds [from, to, new]
    var x = k ? 322 : 190, at = [], bonds = [];
    function add(s, px, py, to, fresh) { at.push([s, px, py]); if (to !== undefined) bonds.push([to, at.length - 1, fresh]); return at.length - 1; }
    function unit(px, side) {
      var p = add("P", px, MID), top = add("O", px, MID - 36, p), out = add("O", px + side * 38, MID, p);
      add("O", px, MID + 36, p);
      if (!ion) add("H", px + side * 18, MID - 44, top);
      add("H", px + side * 58, MID, out);
      if (ion) at.push(["-", px + side * 15, MID - 44]);
      return p;
    }
    var left = unit(100, -1), right = unit(x, 1), bridge = add("O", 144, MID, left), o, h;
    if (!k) bonds.push([bridge, right]);
    o = add("O", [330, 226, 238, 280, 280, 280][k], k ? MID : MID - 0, k > 2 ? right : undefined, k === 3);
    if (!k) { at[o][1] = 316; add("H", 304, MID - 17, o); add("H", 332, MID - 12, o); return { at: at, bonds: bonds }; }
    add("H", at[o][1] + 8, MID - 19, o);
    h = add("H", [0, 206, 190, 190, 171, 171][k], MID, k === 1 ? o : k > 3 ? bridge : undefined, k === 4);
    return { at: at, bonds: bonds, h: h };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var paid = 0, k;
      for (k = 0; k < Math.min(v.step, 2); k++) paid += MOVE[k];
      return { paid: paid, back: paid - sum(v.step, v.ion), sum: sum(v.step, v.ion), say: v.step > 4 ? (v.ion ? "ion" : "acid") : SAY[v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = pieces(v.step, v.ion), k, a, b, x, up;
      if (v.step > 4) out.push('<ellipse class="fill-soft" cx="100" cy="' + MID + '" rx="92" ry="60"/><ellipse class="fill-soft" cx="322" cy="' + MID + '" rx="92" ry="60"/>');
      p.bonds.forEach(function (q) { a = p.at[q[0]]; b = p.at[q[1]]; out.push('<path fill="none" class="stick"' + (q[2] ? ' style="stroke:' + GREEN + ';stroke-width:5"' : "") + ' d="M' + a[1] + " " + a[2] + "L" + b[1] + " " + b[2] + '"/>'); });
      p.at.forEach(function (q) {
        var f = FILL[q[0]];
        if (!f) { out.push(text("lab", q[1], q[2] + 4, "\u2212", "middle", ' style="font-size:15px"')); return; }
        out.push('<circle class="atom" cx="' + q[1] + '" cy="' + q[2] + '" r="' + f[2] + '" fill="' + f[0] + '"/>', text("symbol", q[1], t.f2(q[2] + 0.4 * f[2]), q[0], "middle", ' font-size="' + t.f2(1.15 * f[2]) + '" fill="' + f[1] + '"'));
      });
      out.push(text("lab", 8, 156, "kJ/mol", "start"), '<path class="ref" d="M30 ' + Y0 + 'H428"/>', text("num", 24, Y0 + 3.5, "0", "end"));
      for (k = 0; k <= v.step; k++) {
        x = 34 + 66 * k; a = Y0 - K * sum(k, v.ion);
        out.push('<path class="line" style="stroke-width:' + (k === v.step ? 3.2 : 1.4) + '" d="M' + x + " " + t.f2(a) + 'h54"/>');
        if (!k) continue;
        b = Y0 - K * sum(k - 1, v.ion); up = b > a;
        if (k < 5) {
          out.push('<path fill="none" stroke="' + (up ? RED : BLUE) + '" stroke-width="2.2" d="M' + (x - 6) + " " + t.f2(b) + "V" + t.f2(a + (up ? 7 : -7)) + '"/><path fill="' + (up ? RED : BLUE) + '" d="M' + (x - 11) + " " + t.f2(a + (up ? 8 : -8)) + "h10l-5 " + (up ? -8 : 8) + 'Z"/>');
          out.push(text("lab", up ? x - 14 : x + 2, t.f2((a + b) / 2 + 4), (up ? "+" : "\u2212") + t.num(Math.abs(MOVE[k - 1]), 0), up ? "end" : "start"));
        } else out.push(text("lab", x + 27, t.f2(a + 17), t.num(m.sum, 1)));
      }
      out.push(text("num", 61, Y0 + 16, vi ? "bắt đầu" : "start"));
      return out.join("");
    },
  };
})());
