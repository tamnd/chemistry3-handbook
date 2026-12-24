/* A1, chapter 9: 50.0 mL of chloride, 0.0500 mol/L, and silver nitrate, 0.1000 mol/L. The free ions follow from the balance of both and [Ag+][Cl-] = 1.8e-10, as in
   figs/A1/a1-09-pag-curve.py. */
chbFigure("silver-step", (function () {
  var W = 420, H = 246, X0 = 160, X1 = 408, Y0 = 200, DY = 17.6, KS = 1.8e-10, V0 = 50, CA = 0.1, CC = 0.05, M = 143.32, BLUE = "#1D4ED8", RUST = "#B45309";
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function rect(x, y, w, h, more) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" ' + more + "/>";
  }

  function state(v) {
    var all = V0 + v, a = CC * V0 / all, b = CA * v / all, d = a - b, root = Math.sqrt(d * d + 4 * KS), cl, ag;
    if (d >= 0) { cl = (d + root) / 2; ag = KS / cl; } else { ag = (root - d) / 2; cl = KS / ag; }
    return { pcl: -Math.log10(cl), pag: -Math.log10(ag), mg: Math.max(0, (CA * v - ag * all) * M) };
  }
  function X(v) { return X0 + (X1 - X0) * v / 50; }
  function Y(p) { return Y0 - DY * p; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v.v), end = Math.abs(v.v - 25) < 0.05;
      return { pcl: s.pcl, pag: s.pag, mg: s.mg, say: end ? "end" : v.v < 24 ? "before" : v.v < 25 ? "near" : v.v < 26 ? "just" : "after" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect(0, 0, W, H, 'class="bg"')], i, p, top = Y0 - 1.25 * (V0 + v.v), solid = 9 * m.mg / 100;
      // the glass: the liquid rises, and the solid gets more
      out.push(rect(18, top, 96, Y0 - top, 'fill="' + BLUE + '" fill-opacity="0.1"'), rect(18, Y0 - solid, 96, solid, 'fill="#F1F5F9" stroke="#64748B" stroke-width="0.9"'));
      out.push('<path class="glass" d="M18 44L18 ' + Y0 + "L114 " + Y0 + 'L114 44"/>', text("lab", 66, Y0 + 18, "AgCl, " + m.mg.toFixed(0) + " mg"), text("lab", 66, 26, "+ " + t.num(v.v, 1) + " mL"));
      out.push('<path class="fill-a" d="M66 32l3.4 6.5a3.8 3.8 0 1 1 -6.8 0Z"/>');
      for (i = 0; i <= 50; i += 10) out.push('<path class="tick" d="M' + X(i) + " " + Y0 + 'v4"/>', text("num", X(i), Y0 + 15, String(i)));
      for (p = 0; p <= 10; p += 2) out.push('<path class="grid" d="M' + X0 + " " + Y(p) + "L" + X1 + " " + Y(p) + '"/>', text("num", X0 - 6, Y(p) + 3.5, String(p), "end"));
      out.push('<path class="axis" d="M' + X0 + " " + Y(10) + "L" + X0 + " " + Y0 + "L" + X1 + " " + Y0 + '"/>');
      out.push(text("lab", (X0 + X1) / 2, Y0 + 33, vi ? "silver nitrate đã thêm, mL" : "silver nitrate added, mL"));
      [["pcl", BLUE, "pCl"], ["pag", RUST, "pAg"]].forEach(function (c) {
        var gone = [], rest = [], k, at;
        for (k = 1; k <= 500; k++) {
          at = t.f2(X(k / 10)) + " " + t.f2(Y(state(k / 10)[c[0]]));
          if (k / 10 <= v.v + 1e-9) gone.push(at);
          if (k / 10 >= v.v - 1e-9) rest.push(at);
        }
        if (rest.length > 1) out.push('<path fill="none" stroke="' + c[1] + '" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="3 3" d="M' + rest.join("L") + '"/>');
        if (gone.length > 1) out.push('<path fill="none" stroke="' + c[1] + '" stroke-width="2.2" d="M' + gone.join("L") + '"/>');
        out.push('<circle r="4.2" fill="' + c[1] + '" cx="' + t.f2(X(v.v)) + '" cy="' + t.f2(Y(m[c[0]])) + '"/>');
      });
      out.push(text("lab", X(6), Y(0.45), "pCl"), text("lab", X(6), Y(8.9), "pAg"));
      return out.join("");
    },
  };
})());
