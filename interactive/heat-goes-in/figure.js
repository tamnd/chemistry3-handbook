/* E3, chapter 4: heat goes into a flat piece of food of thickness d from both sides. The skin has 60 degrees at once, the piece starts at 5 degrees.
   The temperature is the sine series of the heat equation, and the dot stands at t = d^2 / (4 alpha). */
chbFigure("heat-goes-in", (function () {
  var ALPHA = 1.4e-7, START = 5, BATH = 60, MINUTES = 60, TOP = 70;
  var W = 420, HIGH = 240, L = 152, R = 408, T = 30, D = 196, TEAL = "#0F6868", GREY = "#6B7280", RED = "#B91C1C", BLUE = "#0369A1", MEAT = "#BE123C";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function warm(min, cm, place) {                                                 // the temperature after min minutes at the depth place * d
    if (min <= 0) return START;
    var s = 0, m, d = cm / 100;
    for (m = 1; m < 200; m += 2) s += 4 / Math.PI / m * Math.sin(m * Math.PI * place) * Math.exp(-Math.pow(m * Math.PI / d, 2) * ALPHA * min * 60);
    return BATH - (BATH - START) * s;
  }
  function time(cm) { return Math.pow(cm / 100, 2) / (4 * ALPHA) / 60; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + HIGH,
    model: function (v) {
      var t = time(v.thick);
      return { minutes: t, middle: warm(t, v.thick, 0.5), say: v.thick === 2 ? "start" : v.thick === 4 ? "twice" : v.thick === 1 ? "half" : "square" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HIGH + '"/>'];
      function x(min) { return L + (R - L) * min / MINUTES; }
      function y(c) { return D - (D - T) * c / TOP; }
      function line(p, q, r, s, more) { out.push('<line class="line" x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      function words(p, q, s, more, anchor) { out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || 'style="font-size:12px"') + ">" + s + "</text>"); }
      function curve(place, hex, wide, dash) {
        var points = [], k;
        for (k = 0; k <= 240; k++) points.push(t.f2(x(k / 4)) + " " + t.f2(y(warm(k / 4, v.thick, place))));
        out.push('<path d="M' + points.join(" L") + '" fill="none" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + "/>");
      }
      var wide = 20 * v.thick, a = 62 - wide / 2, b = 62 + wide / 2;               // the piece of food, 20 units for one centimetre
      out.push('<rect x="' + t.f2(a) + '" y="62" width="' + t.f2(wide) + '" height="' + (D - 62) + '" fill="' + MEAT + '" fill-opacity="0.16" stroke-width="1.4" ' + ink("stroke", MEAT) + "/>");
      line(62, 62, 62, D, ink("stroke", TEAL, "stroke-width:2"));
      line((a + 62) / 2, 62, (a + 62) / 2, D, ink("stroke", GREY, "stroke-width:1.6;stroke-dasharray:5 4"));
      line(a, 52, b, 52); line(a, 48, a, 56); line(b, 48, b, 56);
      words(62, 42, "d = " + v.thick + " cm");
      line(L, D, R, D); line(L, D, L, T - 6);
      [0, 10, 20, 30, 40, 50, 60].forEach(function (h) { line(x(h), D, x(h), D + 4); words(x(h) - (h === 60 ? 4 : 0), D + 17, h); });
      [0, 20, 40, 60].forEach(function (c) { line(L - 4, y(c), L, y(c)); words(L - 7, y(c) + 4, c, null, "end"); });
      words(L - 14, 14, "T / °C", null, "start");
      words((L + R) / 2, HIGH - 8, "t / min");
      line(L, y(BATH), R, y(BATH), ink("stroke", BLUE, "stroke-dasharray:3 3"));
      curve(0.25, GREY, 1.8, true);
      curve(0.5, TEAL, 2.8);
      line(x(m.minutes), D, x(m.minutes), y(m.middle), 'style="stroke-dasharray:3 3"');
      out.push('<circle cx="' + t.f2(x(m.minutes)) + '" cy="' + t.f2(y(m.middle)) + '" r="5" ' + ink("fill", RED) + "/>");
      words(x(m.minutes) + (m.minutes > 40 ? -6 : 6), D - 10, "t = " + m.minutes.toFixed(1), ink("fill", RED, "font-size:12px"), m.minutes > 40 ? "end" : "start");
      return decimals(out.join(""), t);
    }
  };
})());
