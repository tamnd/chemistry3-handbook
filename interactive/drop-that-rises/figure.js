/* E3, chapter 10: a drop of oil rises in a glass of 8 cm. Stokes: v = d^2 * 80 kg/m3 * g / (18 eta), one drop far from all others and from the wall.
   The slider for the liquid gives eta in mPa s, and the drop in the glass stands where it is after one day. */
chbFigure("drop-that-rises", (function () {
  var G = 9.81, DENSITY = 80, GLASS = 8, DAY = 24;
  var W = 420, HIGH = 240, L = 156, R = 404, T = 32, D = 196, TEAL = "#0F6868", GREY = "#6B7280", FAT = "#A16207", WATER = "#0369A1";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function speed(d, eta) { return Math.pow(d * 1e-6, 2) * DENSITY * G / (18 * eta * 1e-3) * 3600 * 100; }          // cm in an hour

  return {
    view: "0 0 " + W + " " + HIGH,
    model: function (v) {
      var s = speed(v.size, v.eta), t = GLASS / s;
      var say = v.size === 5 && v.eta === 1 ? "start" : v.size === 10 && v.eta === 1 ? "twice" : v.size === 5 ? "liquid" : t > 24 * 7 ? "stays" : "square";
      return { way: s, hours: t, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HIGH + '"/>'];
      function x(h) { return L + (R - L) * h / DAY; }
      function y(cm) { return D - (D - T) * cm / GLASS; }
      function line(p, q, r, s, more) { out.push('<line class="line" x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      function words(p, q, s, more, anchor) { out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || 'style="font-size:12px"') + ">" + s + "</text>"); }
      var up = Math.min(GLASS, m.way * DAY), end = Math.min(DAY, m.hours);
      out.push('<rect x="24" y="' + T + '" width="76" height="' + (D - T) + '" fill="' + WATER + '" fill-opacity="0.14"/>');
      line(24, T, 100, T);
      line(24, T - 14, 24, D, ink("stroke", GREY, "stroke-width:2")); line(100, T - 14, 100, D, ink("stroke", GREY, "stroke-width:2")); line(24, D, 100, D, ink("stroke", GREY, "stroke-width:2"));
      line(62, D - 4, 62, y(up), 'style="stroke-dasharray:3 3"');
      out.push('<circle cx="62" cy="' + t.f2(y(up)) + '" r="' + t.f2(2 + 0.45 * v.size) + '" fill="#FDE68A" stroke-width="1.4" ' + ink("stroke", FAT) + "/>");
      words(62, D + 17, "24 h");
      line(L, D, R, D); line(L, D, L, T - 6);
      [0, 6, 12, 18, 24].forEach(function (h) { line(x(h), D, x(h), D + 4); words(x(h) - (h === 24 ? 4 : 0), D + 17, h); });
      [0, 2, 4, 6, 8].forEach(function (c) { line(L - 4, y(c), L, y(c)); words(L - 7, y(c) + 4, c, null, "end"); });
      words(L - 14, 14, "h / cm", null, "start");
      words((L + R) / 2, HIGH - 8, "t / h");
      line(L, y(GLASS), R, y(GLASS), ink("stroke", WATER, "stroke-dasharray:3 3"));
      out.push('<path d="M' + t.f2(x(0)) + " " + t.f2(y(0)) + " L" + t.f2(x(end)) + " " + t.f2(y(m.way * end)) + '" fill="none" stroke-width="2.8" ' + ink("stroke", TEAL) + "/>");
      if (m.hours <= DAY) out.push('<circle cx="' + t.f2(x(m.hours)) + '" cy="' + t.f2(y(GLASS)) + '" r="5" ' + ink("fill", TEAL) + "/>");
      return out.join("");
    }
  };
})());
