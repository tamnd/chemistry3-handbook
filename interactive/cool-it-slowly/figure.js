/* P6, chapter 6: how the levels J of hydrogen are filled at a temperature that the reader chooses, in a gas that was cooled fast and
   stays at one to three, and in a gas that had time to follow; see figure.yaml. The colours are those of figs/P6/_p6.py. */
chbFigure("cool-it-slowly", (function () {
  var W = 440, H = 270, TH = 85.35, FOOT = 232, UP = 9, LAST = 4, WIDE = 118, LEFT = [48, 268];
  var EVEN = "#1D4ED8", ODD = "#BE123C", GREY = "#6B7280";
  function term(j, T) { return (2 * j + 1) * Math.exp(-j * (j + 1) * TH / T); }
  /* the sum, the mean energy in kelvin and the heat in R of the levels with the weights a for even and b for odd J */
  function group(a, b, T) {
    var j, w, e, q = 0, m = 0, s = 0;
    for (j = 0; j < 30; j++) {
      w = (j % 2 ? b : a) * term(j, T);
      e = j * (j + 1) * TH;
      q += w;
      m += w * e;
      s += w * e * e;
    }
    m /= q;
    return { q: q, heat: (s / q - m * m) / (T * T) };
  }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = group(1, 0, v.T), b = group(0, 1, v.T), all = group(1, 3, v.T), para = a.q / (a.q + 3 * b.q);
      return { para: 100 * para, stays: 0.25 * a.heat + 0.75 * b.heat, follows: all.heat, even: a.q, odd: b.q,
        say: v.T < 40 ? "cold" : v.T < 200 ? "apart" : "warm" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, j, p, share, x, y, color;
      function n(s) { return vi ? String(s).replace(".", ",") : String(s); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 2; i++) {
        x = LEFT[i];
        p = i ? m.para / 100 : 0.25;
        out.push(text("lab", x + WIDE / 2, 20, i ? (vi ? "sau khi nghỉ lâu" : "after a long rest") : (vi ? "làm lạnh nhanh" : "cooled fast")));
        for (j = 0; j <= LAST; j++) {
          y = FOOT - UP * j * (j + 1);
          color = j % 2 ? ODD : EVEN;
          share = j % 2 ? (1 - p) * term(j, v.T) / m.odd : p * term(j, v.T) / m.even;
          out.push('<line x1="' + x + '" y1="' + y + '" x2="' + (x + WIDE) + '" y2="' + y + '" stroke="' + GREY + '" stroke-width="0.8"/>');
          if (share > 0.0005) out.push('<rect x="' + x + '" y="' + (y - 11) + '" width="' + t.f2(WIDE * share) + '" height="11" fill="' + color + '" fill-opacity="' + (j % 2 ? 0.55 : 0.2) + '" stroke="' + color + '" stroke-width="1.2"/>');
          out.push(text("num", x - 6, y, "J = " + j, "end", ' style="fill:' + color + '"'));
          out.push(text("num", x + WIDE * share + 6, y - 2, n((100 * share).toFixed(1)) + " %", "start", ' style="fill:' + color + '"'));
        }
      }
      out.push(text("lab", W / 2, 258, "T = " + v.T + " K"));
      return out.join("");
    }
  };
})());
