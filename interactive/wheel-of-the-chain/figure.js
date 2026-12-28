/* E3, chapter 7: one radical goes round the wheel. An odd step takes up oxygen, an even step takes a hydrogen atom from the next chain and gives
   a hydroperoxide. The one radical is always there, as R or as ROO. The piles at the sides count what went in and what came out. */
chbFigure("wheel-of-the-chain", (function () {
  var W = 420, HIGH = 240, X = 210, Y = 118, A = 88, B = 66, OIL = "#A16207", RED = "#B91C1C", TEAL = "#0F6B66";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function at(deg) { var a = deg * Math.PI / 180; return [X + A * Math.cos(a), Y - B * Math.sin(a)]; }

  return {
    view: "0 0 " + W + " " + HIGH,
    model: function (v) {
      var made = Math.floor(v.step / 2);
      return { oxygen: Math.ceil(v.step / 2), chains: made, products: made, radicals: 1, say: v.step % 2 ? "peroxyl" : "carbon" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HIGH + '"/>'];
      function words(x, y, s, more, anchor) { out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (more || "") + ">" + s + "</text>"); }
      function tip(p, u, hex) {
        out.push('<path d="M' + [0, 2.65, -2.65].map(function (e) { return e ? t.f2(p[0] + 11 * Math.cos(u + e)) + " " + t.f2(p[1] + 11 * Math.sin(u + e)) : t.f2(p[0]) + " " + t.f2(p[1]); }).join(" L") + ' Z" ' + ink("fill", hex) + "/>");
      }
      function arc(from, to, on) {
        var p = [], k, q, r;
        for (k = 0; k <= 30; k++) { q = at(from + (to - from) * k / 30); p.push(t.f2(q[0]) + " " + t.f2(q[1])); }
        q = at(to); r = at(to - (to - from) / 20);
        out.push('<path d="M' + p.join(" L") + '" fill="none" stroke-width="' + (on ? 5 : 2.4) + '" ' + ink("stroke", OIL) + "/>");
        tip([q[0] + 3 * (q[0] - r[0]) / Math.hypot(q[0] - r[0], q[1] - r[1]), q[1] + 3 * (q[1] - r[1]) / Math.hypot(q[0] - r[0], q[1] - r[1])], Math.atan2(q[1] - r[1], q[0] - r[0]), OIL);
      }
      var odd = v.step % 2 === 1;
      arc(152, 30, odd);                              // the way of the step that was the last one is thick
      arc(-28, -150, !odd && v.step > 0);
      [["R", 180, !odd], ["ROO", 0, odd]].forEach(function (s) {
        var p = at(s[1]);
        if (s[2]) out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="24" fill="' + RED + '" opacity="0.18"/>');
        words(p[0] - (s[2] ? 4 : 0), p[1] + 5, s[0], 'style="font-size:15px' + (s[2] ? "" : ";opacity:0.45") + '"');
        if (s[2]) out.push('<circle cx="' + t.f2(p[0] + (s[0] === "R" ? 7 : 18)) + '" cy="' + t.f2(p[1]) + '" r="3.6" ' + ink("fill", RED) + "/>");
      });
      words(X, 40, odd ? "+ O₂" : "", ink("fill", RED, "font-size:14px"));
      words(X, 208, !odd && v.step > 0 ? "+ RH, − ROOH" : "", 'style="font-size:14px"');
      function pile(x, y, name, n, hex) {
        var k;
        words(x, y - 13, name, 'style="font-size:13px"');
        for (k = 0; k < n; k++) out.push('<rect x="' + t.f2(x - 25 + 17 * (k % 3)) + '" y="' + t.f2(y + 14 * Math.floor(k / 3)) + '" width="14" height="11" rx="2" fill="' + hex + '" fill-opacity="0.35" ' + 'stroke="' + hex + '"/>');
      }
      pile(48, 50, "O₂ used", m.oxygen, RED);
      pile(48, 158, "RH used", m.chains, OIL);
      pile(372, 104, "ROOH made", m.products, TEAL);
      return out.join("");
    }
  };
})());
