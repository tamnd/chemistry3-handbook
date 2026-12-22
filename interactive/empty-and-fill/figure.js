/* F2, chapter 11: a flask is emptied until a share is left and filled with clean gas, n times. Left the flask with its old gas, right the scale of powers of ten. */
chbFigure("empty-and-fill", (function () {
  var W = 440, H = 300, RED = "#C0392B", BLUE = "#3357A8", GAS = "#DDE2F0", CX = 105, CY = 158, R = 84, FIRST = 8.4e6, N = 100;
  var X0 = 262, X1 = 424, Y0 = 34, Y1 = 252, LOW = -8;

  function spot(k) {
    var r = (R - 9) * Math.sqrt((k + 0.5) / N), a = 2.399963 * k;
    return [CX + r * Math.cos(a), CY + r * Math.sin(a)];
  }
  function x(n) { return X0 + (X1 - X0) * n / 6; }
  function y(e) { return Y0 + (Y1 - Y0) * e / LOW; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var part = Math.pow(v.share / 100, v.steps), left = FIRST * part;
      return { one: 1 / part, left: left, say: v.steps === 0 ? "air" : part > 1e-3 ? "some" : part > 1.0000001e-6 ? "little" : "million" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], old = Math.round(N / m.one), k, p, e, step = Math.log(v.share / 100) / Math.LN10, words = ["1", "1/100", "1/10" + "\u2009" + "000", "10\u207B\u2076", "10\u207B\u2078"], pts = [];
      out.push('<rect x="' + (CX - 16) + '" y="50" width="32" height="36" fill="' + GAS + '" stroke="#3B78A8" stroke-width="2.5"/>');
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill="' + GAS + '" stroke="#3B78A8" stroke-width="2.5"/>');
      for (k = 0; k < N; k++) {
        p = spot((k * 37) % N);
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="4.2" fill="' + (k < old ? RED : BLUE) + '" fill-opacity="' + (k < old ? 1 : 0.45) + '"/>');
      }
      out.push('<text class="lab" x="' + CX + '" y="' + (CY + R + 22) + '" text-anchor="middle" fill="' + RED + '">' + (vi ? old + " trong 100 là khí cũ" : old + " in 100 are the first gas") + "</text>");
      for (k = 0; k <= 4; k++) {
        e = y(-2 * k);
        out.push('<path class="grid" d="M' + X0 + " " + t.f2(e) + "H" + X1 + '"/>');
        out.push('<text class="tick" x="' + (X0 - 6) + '" y="' + t.f2(e + 4) + '" text-anchor="end">' + words[k] + "</text>");
      }
      out.push('<path class="axis" d="M' + X0 + " " + Y0 + "V" + Y1 + "H" + X1 + '"/>');
      for (k = 0; k <= 6; k++) {
        out.push('<text class="tick" x="' + t.f2(x(k)) + '" y="' + (Y1 + 16) + '" text-anchor="middle">' + k + "</text>");
        if (k * step >= LOW - 1e-9) { pts.push([x(k), y(k * step)]); }
      }
      out.push('<text class="lab" x="' + ((X0 + X1) / 2) + '" y="' + (Y1 + 36) + '" text-anchor="middle">' + (vi ? "số lần" : "steps") + "</text>");
      out.push('<path d="M' + pts.map(function (q) { return t.f2(q[0]) + " " + t.f2(q[1]); }).join("L") + '" fill="none" stroke="' + BLUE + '" stroke-width="2" stroke-opacity="0.5"/>');
      e = v.steps * step;
      if (e >= LOW - 1e-9) {
        out.push('<circle cx="' + t.f2(x(v.steps)) + '" cy="' + t.f2(y(e)) + '" r="6" fill="' + RED + '"/>');
      } else {                                      /* below the scale: an arrow at its foot */
        out.push('<path d="M' + t.f2(x(v.steps) - 7) + " " + (Y1 - 14) + "h14l-7 12Z" + '" fill="' + RED + '"/>');
      }
      return out.join("");
    },
  };
})());
