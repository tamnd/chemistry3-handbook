/* F5, chapter 1: blue vitriol in three views, with the water molecules counted one by one. The masses are those of elements.yaml. The
   still twin is figs/F5/f5-01-bytes.py. */
chbFigure("count-the-water", (function () {
  var W = 480, H = 220, SALT = 63.546 + 32.06 + 4 * 15.999, WATER = 2 * 1.008 + 15.999, AT = [[190, 124], [226, 110], [262, 124], [298, 110], [244, 162]];

  function ball(x, y, r, fill, faint) { return '<circle class="atom" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + fill + '"' + (faint ? ' opacity="0.25"' : "") + "/>"; }
  function word(x, y, s, size, anchor) { return '<text x="' + x + '" y="' + y + '" font-size="' + (size || 12) + '" text-anchor="' + (anchor || "middle") + '" fill="currentColor">' + s + "</text>"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var water = v.n * WATER, mass = SALT + water;
      return { mass: mass, share: 100 * water / mass, say: v.n === 0 ? "none" : v.n === 5 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 162, 324].forEach(function (x) { out.push('<rect class="grid" x="' + (x + 1) + '" y="1" width="154" height="192"/>'); });
      out.push('<g stroke="#1a1a1a" stroke-width="1"><path fill="#1F6FD1" d="M27 146L97 158L110 102L41 86Z"/><path fill="#1556A8" d="M97 158L131 136L141 85L110 102Z"/><path fill="#5B9BE6" d="M41 86L110 102L141 85L75 69Z"/></g>');
      out.push(word(78, 212, vi ? "bạn thấy gì" : "what you see"), word(240, 212, vi ? "các hạt làm gì" : "what the particles do"), word(402, 212, vi ? "kí hiệu nói gì" : "what the symbols say"));
      out.push(ball(200, 45, 15, "#C88033"), word(200, 22, "Cu²⁺", 11));
      [45, 135, 225, 315].forEach(function (a) { a *= Math.PI / 180; out.push(ball(275 + 14 * Math.cos(a), 47 + 14 * Math.sin(a), 9, "#C30503")); });
      out.push(ball(275, 47, 10, "#F5D400"), word(275, 20, "SO₄²⁻", 11));
      AT.forEach(function (p, k) {
        var faint = k >= v.n;
        [-1, 1].forEach(function (s) { out.push(ball(p[0] + 10 * s, p[1] + 8, 6, "#FFFFFF", faint)); });
        out.push(ball(p[0], p[1], 10, "#C30503", faint));
        if (!faint) out.push(word(p[0], p[1] + 30, k + 1, 11));
      });
      out.push(word(402, 32, "CuSO₄·5H₂O", 14), word(338, 70, "CuSO₄", 13, "start"), word(466, 70, SALT.toFixed(3), 13, "end"));
      if (v.n) out.push(word(338, 96, v.n + " × H₂O", 13, "start"), word(466, 96, (v.n * WATER).toFixed(3), 13, "end"));
      out.push('<path d="M392 108H468" stroke="currentColor" stroke-width="1"/>', word(466, 130, m.mass.toFixed(3), 13, "end"), word(466, 150, "g/mol", 11, "end"));
      return decimals(out.join(""), t);
    },
  };
})());
