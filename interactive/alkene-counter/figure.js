/* O1, chapter 9: the two parts of an alkene mixture from the numbers of hydrogen atoms and the preference for one inner hydrogen atom. */
chbFigure("alkene-counter", (function () {
  var W = 420, H = 214, X0 = 24, X1 = 396, RT = 8.314462618e-3 * 298.15, IN = "#0F766E", OUT = "#B45309";
  function share(a, b, q) { return 100 * a * q / (a * q + b); }
  function text(x, y, s, anchor, cls) { return '<text class="' + (cls || "lab") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = share(v.a, v.b, v.q);
      return { x: x, chance: share(v.a, v.b, 1), hill: RT * Math.log(v.q), say: v.q === 1 ? "chance" : Math.abs(x - 50) < 2 ? "even" : x > 50 ? "inner" : "outer" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, n = v.a + v.b;
      for (k = 0; k < n; k += 1) {
        x = W / 2 + (k - (n - 1) / 2) * 34 + (k < v.a ? -8 : 8);
        out.push('<circle class="atom" cx="' + t.f2(x) + '" cy="34" r="12" fill="' + (k < v.a ? IN : OUT) + '"/><text x="' + t.f2(x) + '" y="38.5" text-anchor="middle" font-size="13" fill="#FFFFFF">H</text>');
      }
      [[m.chance, 92, vi ? "nếu chỉ do ngẫu nhiên" : "if only chance decides"], [m.x, 160, vi ? "với ưu tiên đã chọn" : "with your preference"]].forEach(function (r) {
        var c = X0 + (X1 - X0) * r[0] / 100;
        out.push(text(X0, r[1] - 7, r[2], "start", "num"));
        out.push('<rect x="' + X0 + '" y="' + r[1] + '" width="' + t.f2(c - X0) + '" height="28" fill="' + IN + '"/><rect x="' + t.f2(c) + '" y="' + r[1] + '" width="' + t.f2(X1 - c) + '" height="28" fill="' + OUT + '"/>');
        [[(X0 + c) / 2, r[0]], [(c + X1) / 2, 100 - r[0]]].forEach(function (p) {
          if (p[1] > 9) { out.push('<text x="' + t.f2(p[0]) + '" y="' + (r[1] + 19) + '" text-anchor="middle" font-size="13" fill="#FFFFFF">' + t.num(p[1], 0) + " %</text>"); }
        });
      });
      out.push(text(X0, 207, vi ? "H bên trong" : "inner hydrogen", "start", "num"), text(X1, 207, vi ? "H bên ngoài" : "outer hydrogen", "end", "num"));
      return out.join("");
    },
  };
})());
