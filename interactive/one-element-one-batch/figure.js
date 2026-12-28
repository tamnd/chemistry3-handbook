/* E4, chapter 5: two hundred atoms of a trace share themselves out between a melt and its crystals. See figure.yaml. */
chbFigure("one-element-one-batch", (function () {
  var W = 440, H = 280, N = 200, X0 = 24, Y0 = 34, SIDE = 214;
  function state(v) {
    var F = v.share / 100, part = F / (F + v.coefficient * (1 - F));
    return { F: F, part: part, rich: part / F, poor: F < 1 ? (1 - part) / (1 - F) : null };
  }
  /* n places in a box, on a grid that is shaken a little, always in the same way */
  function places(n, x, y, w, h, seed) {
    var out = [], v = seed, cols = Math.max(1, Math.round(Math.sqrt(n * w / h))), rows = Math.ceil(n / cols), k, a, b, r = Math.min(3, h / 2);
    for (k = 0; k < n; k++) {
      v = (v * 7919 + 104729) % 1000003; a = (v % 1000) / 1000 - 0.5;
      v = (v * 7919 + 104729) % 1000003; b = (v % 1000) / 1000 - 0.5;
      out.push([x + 3 + (w - 6) * (k % cols + 0.5 + 0.5 * a) / cols, y + r + (h - 2 * r) * (Math.floor(k / cols) + 0.5 + 0.5 * b) / rows]);
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v), D = v.coefficient, atoms = N * s.part;
      return { atoms: atoms, crystal: N - atoms, rich: s.rich,
        say: v.share === 10 && D === 0.1 ? "start" : D === 0 ? "no-seat" : v.share === 100 ? "all-melt" : D === 1 ? "same" : D > 1 ? "stays" : s.part >= 0.5 ? "most-in-melt" : "most-in-crystals" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = state(v), top = SIDE * s.F, inside = Math.round(m.atoms), out = [], ink = 'style="stroke:var(--ink, #1a1a1a)"';
      function word(x, y, w) { return '<text class="lab" x="' + x + '" y="' + t.f2(y) + '">' + w + "</text>"; }
      function dot(p) { out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="2.4" fill="#BE123C"/>'); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + SIDE + '" height="' + SIDE + '" fill="#D9E5CB"/>');
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + SIDE + '" height="' + t.f2(top) + '" fill="#F2C48D" stroke="#D97706"/>');
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + SIDE + '" height="' + SIDE + '" fill="none" ' + ink + ' stroke-width="1.3"/>');
      places(inside, X0, Y0, SIDE, top, 9).forEach(dot);
      places(N - inside, X0, Y0 + top, SIDE, SIDE - top, 7).forEach(dot);
      out.push(word(X0, 20, vi ? "một mẻ, mô hình" : "one batch, model"));
      out.push(word(256, 58, vi ? "Khối nóng chảy (cam)" : "Melt (orange)"), word(256, 78, (vi ? "nguyên tử: " : "atoms: ") + inside));
      out.push(word(256, 98, (vi ? "phần khối lượng: " : "share of the mass: ") + v.share + " %"));
      out.push(word(256, 150, vi ? "Tinh thể (xanh)" : "Crystals (green)"), word(256, 170, (vi ? "nguyên tử: " : "atoms: ") + (N - inside)));
      return out.join("");
    }
  };
})());
