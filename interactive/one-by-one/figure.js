/* B2, chapter 4: a flavin between a carrier of two electrons and a row of seven clusters that hold one each. See figure.yaml. */
chbFigure("one-by-one", (function () {
  var W = 440, H = 176, BLUE = "#2563EB", IRON = "#C2570C", HOPS = 8, Y = 92;
  function x(k) { return k === 0 ? 122 : k === HOPS ? 404 : 128 + 32 * k; }       // the stations: 0 the flavin, 1 to 7 the clusters, 8 the end
  function y(k) { return k === 0 || k === HOPS ? Y : Y + (k % 2 ? 5 : -5); }
  // where the two electrons are after a step: -1 is the carrier
  function places(step) { return step === 0 ? [-1, -1] : [Math.min(HOPS, step - 1), Math.max(0, step - 1 - HOPS)]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = places(v.step), count = function (n) { return p.filter(function (q) { return q === n; }).length; };
      return { flavin: count(0), end: count(HOPS), say: v.step === 0 ? "come" : v.step === 1 ? "full" : v.step <= HOPS ? "first" : v.step === HOPS + 1 ? "half" : v.step < 2 * HOPS + 1 ? "second" : "done" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p = places(v.step), vi = t.lang === "vi", k;
      function word(px, py, s, colour) { out.push('<text class="lab" x="' + px + '" y="' + py + '" text-anchor="middle"' + (colour ? ' style="fill:color-mix(in srgb, ' + colour + ' 78%, var(--ink, #1a1a1a))"' : "") + ">" + s + "</text>"); }
      function dot(px, py) { out.push('<circle cx="' + px + '" cy="' + py + '" r="6" fill="' + BLUE + '"/><line x1="' + (px - 3.2) + '" y1="' + py + '" x2="' + (px + 3.2) + '" y2="' + py + '" stroke="#fff" stroke-width="1.4"/>'); }
      function arrow(x1, y1, x2, y2, lift, width) {
        var mx = (x1 + x2) / 2, my = (y1 + y2) / 2 - lift, a = Math.atan2(y2 - my, x2 - mx);
        out.push('<path d="M' + x1 + " " + y1 + "Q" + mx + " " + my + " " + x2 + " " + y2 + '" fill="none" stroke="' + BLUE + '" stroke-width="' + width + '"/><polygon fill="' + BLUE + '" points="' +
          [0, 0.45, -0.45].map(function (d, i) { return t.f2(x2 - (i ? 8 * Math.cos(a + d) : 0)) + "," + t.f2(y2 - (i ? 8 * Math.sin(a + d) : 0)); }).join(" ") + '"/>');
      }
      out.push('<rect x="88" y="34" width="288" height="122" rx="16" fill="#6B7280" fill-opacity="0.09" stroke="#6B7280" stroke-opacity="0.5"/>');
      word(232, 147, vi ? "một enzyme" : "one enzyme");
      out.push('<circle cx="38" cy="' + Y + '" r="22" fill="' + BLUE + '" fill-opacity="' + (v.step ? 0 : 0.14) + '" stroke="' + BLUE + '" stroke-width="1.6"/>');
      word(38, Y + 40, v.step ? 'NAD<tspan dy="-4" font-size="8">+</tspan>' : "NADH");
      out.push('<rect x="101" y="' + (Y - 21) + '" width="42" height="42" rx="7" fill="' + BLUE + '" fill-opacity="' + 0.09 * m.flavin + '" stroke="' + BLUE + '" stroke-width="1.6"/>');
      word(122, Y + 38, "flavin");
      for (k = 1; k < HOPS; k++) out.push('<path d="M' + x(k) + " " + (y(k) - 14) + "l14 14l-14 14l-14 -14z" + '" fill="' + IRON + '" fill-opacity="0.16" stroke="' + IRON + '" stroke-width="1.4"/>');
      word(262, Y + 28, vi ? "các cụm" : "clusters", IRON);
      out.push('<circle cx="404" cy="' + Y + '" r="20" fill="' + BLUE + '" fill-opacity="' + 0.09 * m.end + '" stroke="' + BLUE + '" stroke-width="1.4" stroke-dasharray="4 3"/>');
      word(404, Y + 38, vi ? "cuối" : "end");
      // the move that brought us here
      if (v.step === 1) { arrow(58, Y - 14, 106, Y - 20, 16, 2.6); word(66, 24, vi ? "2 cùng lúc" : "2 together", BLUE); }
      if (v.step > 1) { k = v.step <= HOPS + 1 ? p[0] : p[1]; arrow(x(k - 1), y(k - 1) - 16, x(k) - 2, y(k) - (k === HOPS ? 21 : 16), 14, 1.6); word(232, 24, vi ? "từng electron một" : "one by one", BLUE); }
      if (v.step === 0) { dot(30, Y); dot(46, Y); }
      if (m.flavin === 2) { dot(114, Y); dot(130, Y); }
      if (m.flavin === 1) dot(122, Y);
      p.forEach(function (q) { if (q > 0 && q < HOPS) dot(x(q), y(q)); });
      if (m.end === 1) dot(404, Y);
      if (m.end === 2) { dot(396, Y); dot(412, Y); }
      return out.join("");
    },
  };
})());
