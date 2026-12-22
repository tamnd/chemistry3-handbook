/* F2, chapter 8: the same solvent, once or in parts. At the left the portions, at the right what stays in the water. */
chbFigure("once-or-thrice", (function () {
  var W = 440, H = 270, X0 = 206, X1 = 428, Y0 = 226, Y1 = 38, WET = "#A3BED5", OIL = "#EBD3A6", LIGHT = "#A8741A", MARK = "#B3472F", INK = "#1a1a1a";

  function left(e, n) { return 100 * Math.pow(1 + e / n, -n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.ratio * v.volume / 100, x = left(e, v.parts), floor = 100 * Math.exp(-e);
      return { each: v.volume / v.parts, left: x, once: left(e, 1), floor: floor, say: floor > 50 ? "weak" : v.parts === 1 ? "one" : x - left(e, v.parts + 1) >= 1 ? "gain" : "enough" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, h, shade = Math.max(0.12, m.left / 100);
      function X(n) { return X0 + 20 + 21.5 * (n - 1); }
      function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
      /* the glass with 100 mL of water; the points are the substance that is left, one for each 2 percent */
      out.push('<rect x="22" y="126" width="64" height="100" fill="' + WET + '"/>');
      for (k = 0; k < Math.round(m.left / 2); k++) out.push('<circle cx="' + t.f2(28 + 52 * ((k * 0.7549 + 0.3) % 1)) + '" cy="' + t.f2(133 + 87 * ((k * 0.5698 + 0.4) % 1)) + '" r="2.1" fill="' + INK + '"/>');
      out.push('<path d="M18 104L22 110V226H86V110L90 104" fill="none" stroke="' + INK + '" stroke-width="2"/>');
      out.push('<text class="lab" x="54" y="244" text-anchor="middle">' + (vi ? "nước, 100 mL" : "water, 100 mL") + "</text>");
      /* the solvent on the same scale, cut into its parts */
      h = v.volume;
      for (k = 0; k < v.parts; k++) {
        y = Y0 - h * (k + 1) / v.parts;
        out.push('<rect x="112" y="' + t.f2(y + 0.6) + '" width="44" height="' + t.f2(Math.max(0.6, h / v.parts - 1.2)) + '" fill="' + OIL + '" stroke="' + LIGHT + '" stroke-width="0.9"/>');
      }
      out.push('<text class="lab" x="134" y="244" text-anchor="middle">' + (vi ? "dung môi" : "solvent") + '</text><text class="num" x="134" y="' + t.f2(Y0 - h - 7) + '" text-anchor="middle">' + v.volume + " mL</text>");
      for (k = 0; k <= 100; k += 20) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(k) + '" x2="' + X1 + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 6) + '" y="' + t.f2(Y(k) + 4) + '" text-anchor="end">' + k + "</text>");
      y = Y(m.floor);
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>');
      for (k = 1; k <= 10; k++) {
        x = left(v.ratio * v.volume / 100, k);
        out.push('<line x1="' + X(k) + '" y1="' + Y0 + '" x2="' + X(k) + '" y2="' + t.f2(Y(x)) + '" stroke="' + (k === v.parts ? MARK : WET) + '" stroke-width="' + (k === v.parts ? 3 : 1.5) + '"/>');
        out.push('<circle cx="' + X(k) + '" cy="' + t.f2(Y(x)) + '" r="' + (k === v.parts ? 6 : 4) + '" fill="' + (k === v.parts ? MARK : "#3E78A8") + '"/>');
        out.push('<text class="num" x="' + X(k) + '" y="' + (Y0 + 15) + '" text-anchor="middle">' + k + "</text>");
      }
      out.push('<text class="lab" x="' + X(v.parts) + '" y="' + t.f2(Y(m.left) - 12) + '" text-anchor="middle">' + m.left.toFixed(1).replace(".", vi ? "," : ".") + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<text class="lab" x="' + (X0 - 18) + '" y="18">' + (vi ? "còn lại trong nước, %" : "left in the water, %") + '</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 33) + '" text-anchor="end">' + (vi ? "số phần" : "number of portions") + "</text>");
      return out.join("");
    },
  };
})());
