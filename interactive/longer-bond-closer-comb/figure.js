/* P5, chapter 3: the lines of a stiff stick stand at 2B, 4B, 6B with B = 168576/(m R^2) in waves for each centimetre, m in u and R in pm, as in the still picture figs/P5/p5-03-longer-bond-closer-comb.py. */
chbFigure("longer-bond-closer-comb", (function () {
  var W = 420, H = 232, X0 = 24, X1 = 404, Y0 = 186, YT = 118, LAST = 50, GREEN = "#0F766E", GREY = "#57606B";

  function gap(v) { return 2 * 168576 / (v.m * v.r * v.r); }
  function X(p) { return X0 + (X1 - X0) * p / LAST; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gap(v), n = Math.floor(LAST / g + 1e-9);
      return { half: g / 2, gap: g, lines: n, say: n === 0 ? "none" : n < 8 ? "wide" : n < 25 ? "middle" : "close" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, half = 0.42 * v.r, cx = 150, y = 58;
      out.push('<path stroke="' + GREY + '" stroke-width="5" d="M' + t.f2(cx - half) + " " + y + "H" + t.f2(cx + half) + '"/>');
      [-1, 1].forEach(function (s) { out.push('<circle fill="#C7CDD4" stroke="#1F2328" cx="' + t.f2(cx + s * half) + '" cy="' + y + '" r="13"/>'); });
      out.push('<path fill="none" stroke="' + GREEN + '" stroke-width="1.2" d="M' + t.f2(cx - half) + " " + (y + 26) + "H" + t.f2(cx + half) + "M" + t.f2(cx - half) + " " + (y + 21) + "v10M" + t.f2(cx + half) + " " + (y + 21) + 'v10"/>');
      out.push(text("lab", cx, y + 43, '<tspan font-style="italic">R</tspan> = ' + t.num(v.r, 0) + " pm"));
      out.push(text("lab", X1, 28, (vi ? "khối lượng rút gọn " : "reduced mass ") + t.num(v.m, 1) + " u", "end"));
      for (k = 0; k <= LAST; k += 10) out.push('<path class="tick" d="M' + t.f2(X(k)) + " " + Y0 + 'v4"/>', text("num", X(k), Y0 + 16, String(k)));
      for (k = 1; k <= m.lines; k++) out.push('<path stroke="' + GREEN + '" stroke-width="' + (m.gap > 1 ? 2 : 0.8) + '" d="M' + t.f2(X(k * m.gap)) + " " + YT + "V" + Y0 + '"/>');
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "H" + X1 + '"/>', text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "vị trí, cm⁻¹" : "place, cm⁻¹"));
      return out.join("");
    },
  };
})());
