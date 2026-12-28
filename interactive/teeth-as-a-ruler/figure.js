/* P5, chapter 14: a ruler whose marks the reader moves, under the P branch of carbon monoxide. The teeth are calculated from the two turning constants. The still picture is figs/P5/p5-14-teeth-as-a-ruler.py. */
chbFigure("teeth-as-a-ruler", (function () {
  var W = 420, H = 250, X0 = 14, X1 = 406, A = 2072, Z = 2142.5, TOP = 46, LOW = 138, RULE = 152;
  var BLUE = "#1D4ED8", RED = "#BE123C", GREEN = "#0F766E";
  var B0 = 1.9214, B1 = 1.9042, MID = 2143.27, D = 6.12e-6, NEAR = 1;

  function tooth(j) { return MID - (B0 + B1) * j + (B1 - B0) * j * j + 4 * D * j * j * j; }
  function marks(step) { var a = [], k; for (k = 0; tooth(1) - k * step > 2077; k++) a.push(tooth(1) - k * step); return a; }
  function miss(p) { var best = 1e9, j; for (j = 1; j <= 17; j++) best = Math.min(best, Math.abs(p - tooth(j))); return best; }
  function X(n) { return X0 + (X1 - X0) * (n - A) / (Z - A); }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = marks(v.step), met = 0, sum = 0;
      a.forEach(function (p) { var m = miss(p); sum += m; if (m <= NEAR) met += 1; });
      return { share: 100 * met / a.length, miss: sum / a.length, turn: v.step / 2, say: met === a.length ? "fits" : v.step < 4 ? "narrow" : "wide" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, y, j, d = "", colour = m.say === "fits" ? GREEN : RED;
      for (n = A; n <= Z; n += 0.15) {
        y = 0;
        for (j = 1; j <= 18; j++) y += Math.exp(-0.5 * Math.pow((n - tooth(j)) / 0.45, 2));
        d += (d ? "L" : "M") + t.f2(X(n)) + " " + t.f2(TOP + (LOW - TOP - 8) * Math.min(1, y));
      }
      out.push('<path fill="none" stroke="' + BLUE + '" stroke-width="1.6" d="' + d + '"/>');
      out.push('<rect x="' + X0 + '" y="' + RULE + '" width="' + (X1 - X0) + '" height="26" rx="3" fill="' + colour + '" fill-opacity="0.1" stroke="' + colour + '" stroke-width="1.2"/>');
      marks(v.step).forEach(function (p) {
        out.push('<path fill="none" stroke="' + (miss(p) <= NEAR ? GREEN : RED) + '" stroke-width="2" d="M' + t.f2(X(p)) + " " + RULE + 'v14"/>');
      });
      out.push('<path class="axis" d="M' + X0 + " 196H" + X1 + '"/>');
      for (n = 2080; n <= 2140; n += 10) out.push('<path class="tick" d="M' + t.f2(X(n)) + ' 196v4"/>', text("num", X(n), 212, String(n)));
      out.push(text("lab", X1, 236, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹", "end"));
      out.push(text("lab", X0, 20, (vi ? "cứ " : "a mark each ") + t.num(v.step, 2) + (vi ? " cm⁻¹ một vạch" : " cm⁻¹"), "start", colour));
      return out.join("");
    },
  };
})());
