/* I2, chapter 13: the three forms of the platinum complex against the chloride and the pH. K1 and the pKa are in figs/I2/_i2_13.py, the still picture is in
   figs/I2/i2-13-platinum.py. */
chbFigure("how-much-is-open", (function () {
  var W = 460, H = 290, K = 5.3e-3, PKA = 7.0, X = 44, WIDE = 380, Y = 244, HUES = ["#15803D", "#0E7490", "#7C3AED"];
  function shares(cl, ph) {
    var water = K / cl, oh = water * Math.pow(10, ph - PKA), whole = 1 + water + oh;
    return [100 / whole, 100 * water / whole, 100 * oh / whole];
  }
  function px(u) { return X + WIDE * (u + 1) / 4; }
  function text(x, y, s, anchor, hue) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hue ? ' style="fill:color-mix(in srgb, ' + hue + ' 78%, var(--ink, #1a1a1a))"' : "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(1e-3 * Math.pow(10, v.u), v.ph);
      return { cl: Math.pow(10, v.u), closed: s[0], water: s[1], oh: s[2], say: s[0] > 75 ? "closed" : s[0] < 25 ? "open" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], part = [m.closed, m.water, m.oh];
      var words = vi ? ["hai chloride", "một nước", "nước đã mất một H⁺"] : ["two chlorides", "one water", "the water has lost an H⁺"];
      part.forEach(function (s, i) {
        var y = 26 + 52 * i;
        out.push(text(X, y, words[i], "start", HUES[i]), text(X + WIDE, y, t.num(s, 0) + (vi ? " %" : "%"), "end", HUES[i]));
        out.push('<rect class="band" x="' + X + '" y="' + (y + 7) + '" width="' + WIDE + '" height="16" rx="3"/><rect x="' + X + '" y="' + (y + 7) + '" width="' + (WIDE * s / 100).toFixed(1) + '" height="16" rx="3" fill="' + HUES[i] + '"/>');
      });
      out.push('<line class="axis" x1="' + X + '" y1="' + Y + '" x2="' + (X + WIDE) + '" y2="' + Y + '"/>');
      [-1, 0, 1, 2, 3].forEach(function (u) { out.push('<line class="axis" x1="' + px(u).toFixed(1) + '" y1="' + Y + '" x2="' + px(u).toFixed(1) + '" y2="' + (Y + 6) + '"/>', text(px(u), Y + 21, t.num(Math.pow(10, u), u < 0 ? 1 : 0))); });
      out.push(text(X + WIDE, H - 6, "chloride, mmol/L", "end"));
      [[4, vi ? "tế bào" : "cell"], [103, vi ? "máu" : "blood"]].forEach(function (g) {
        var x = px(Math.log(g[0]) / Math.LN10);
        out.push('<line class="axis" x1="' + x.toFixed(1) + '" y1="' + (Y - 26) + '" x2="' + x.toFixed(1) + '" y2="' + Y + '" stroke-dasharray="3 3"/>', text(x, Y - 32, g[1]));
      });
      out.push('<circle cx="' + px(v.u).toFixed(1) + '" cy="' + Y + '" r="8" fill="#B45309"/>');
      return out.join("");
    },
  };
})());
