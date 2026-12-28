/* I3, chapter 4: from the held alkene to the ring of three. The distance runs in equal steps between two measured ends; no molecule is calculated. See figure.yaml. */
chbFigure("slide-the-giving-back", (function () {
  var W = 440, H = 300, FREE = 133.9, RING = 150.1, METAL = "#475569", GIFT = "#1D4ED8", X = 220, Y = 205;

  function line(t, a, b, colour, width, dash) {
    return '<line x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '" stroke="' + colour + '" style="stroke:color-mix(in srgb, ' + colour +
      ' 70%, var(--ink, #1a1a1a))" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="6 5"' : "") + "/>";
  }
  function ball(t, p, r, fill, name) {
    return '<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + r + '" fill="' + fill + '" stroke="#1a1a1a"/>' +
      (name ? '<text class="lab" text-anchor="middle" style="fill:#1a1a1a" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '">' + name + "</text>" : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { distance: FREE + (RING - FREE) * v.share / 100, lean: 0.3 * v.share, say: v.share === 0 ? "left" : v.share === 100 ? "right" : v.share < 50 ? "near-left" : "near-right" };
    },
    draw: function (v, m, t) {
      var s = v.share / 100, a = 0.72 * m.distance / 2, up = Y - 105, lean = m.lean * Math.PI / 180, vi = t.lang === "vi";
      var ends = [[X - a, up], [X + a, up]], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      if (s < 1) out += line(t, [X, Y], [X, up + 7], GIFT, 4 - 2.5 * s, false);
      if (s > 0) ends.forEach(function (e) { out += line(t, [X, Y], e, METAL, 1 + 3 * s, s < 1); });
      ends.forEach(function (e, i) {
        [-1, 1].forEach(function (w) {
          var h = [e[0] + (2 * i - 1) * 52 * Math.cos(lean), e[1] - 52 * Math.sin(lean) + 13 * w];
          out += line(t, e, h, METAL, 2.5, false) + ball(t, h, 9, "#FFFFFF", "H");
        });
      });
      out += line(t, ends[0], ends[1], METAL, 4, false);
      if (s < 1) out += line(t, [ends[0][0], up + 9], [ends[1][0], up + 9], METAL, 4 * (1 - s) + 0.6, s > 0);
      ends.forEach(function (e) { out += ball(t, e, 13, "#CBD2DA", "C"); });
      out += ball(t, [X, Y], 21, "#CBD5E1", "M");
      /* the scale with its two ends */
      var q = 80 + 280 * s;
      out += line(t, [80, 262], [360, 262], METAL, 3, false) + '<circle cx="' + t.f2(q) + '" cy="262" r="7" fill="' + GIFT + '" stroke="#ffffff"/>';
      [[80, t.num(FREE, 1)], [360, t.num(RING, 1)]].forEach(function (e) { out += '<text class="lab" text-anchor="middle" x="' + e[0] + '" y="288">' + e[1] + " pm</text>"; });
      out += '<text class="lab" text-anchor="middle" x="220" y="288">' + (vi ? "khoảng cách C\u2212C" : "distance C\u2212C") + "</text>";
      return out;
    },
  };
})());
