/* M3, chapter 10: the temperature along a bar of 20 by 4 mm that hangs on a pan of 180 degrees in air of 20 degrees (eq:xpn-handle).
   The still twin is m3-10-handle-along-its-length in figs/M3/m3-10-lead.py. */
chbFigure("handle-along-its-length", (function () {
  var W = 460, H = 300, PAN = 180, AIR = 20, LIMIT = 43, AREA = 80e-6, ROUND = 0.048, TAKE = 10, HOT = "#DC2626", COOL = "#0F6868", GREY = "#6B7280";
  function mix(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function pale(hex, part) { return "fill:color-mix(in srgb, " + hex + " " + part + "%, var(--bg, #fff));" + mix("stroke", hex); }
  function f1(x) { return x.toFixed(1); }
  function cosh(x) { return (Math.exp(x) + Math.exp(-x)) / 2; }
  function decay(lam) { return 1000 * Math.sqrt(lam * AREA / (TAKE * ROUND)); }
  function warm(x, v) { var d = decay(v.lam); return AIR + (PAN - AIR) * cosh((v.len - x) / d) / cosh(v.len / d); }
  function room(v) {                                   /* the length in mm from the end that is not above the limit */
    var d = decay(v.lam), q = (LIMIT - AIR) / (PAN - AIR) * cosh(v.len / d);
    return q < 1 ? 0 : Math.min(v.len, d * Math.log(q + Math.sqrt(q * q - 1)));
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = room(v);
      return { decay: decay(v.lam), end: warm(v.len, v), room: r, say: r <= 0 ? "hot" : r < 90 ? "part" : "cool" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [], i, s, x0 = 50, x1 = 440, y0 = 205, y1 = 40, xe, xr;
      function px(x) { return x0 + (x1 - x0) * x / 300; }
      function py(q) { return y0 - (y0 - y1) * q / 180; }
      function word(x, y, s, a) { return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
      function line(a, b, c, d, hex, w, dash) { return '<line x1="' + f1(a) + '" y1="' + f1(b) + '" x2="' + f1(c) + '" y2="' + f1(d) + '" style="stroke-width:' + w + ";" + (dash ? "stroke-dasharray:5 4;" : "") + mix("stroke", hex) + '"/>'; }
      out += line(x0, y0, x1, y0, GREY, 1.2) + line(x0, y0, x0, y1 - 8, GREY, 1.2);
      for (i = 0; i <= 180; i += 60) out += line(x0 - 4, py(i), x0, py(i), GREY, 1.2) + word(x0 - 7, py(i) + 5, i, "end");
      for (i = 0; i <= 300; i += 100) out += line(px(i), y0, px(i), y0 + 4, GREY, 1.2) + word(px(i) - (i === 300 ? 6 : 0), y0 + 19, i);
      out += word(6, 20, vi ? "nhiệt độ, °C" : "temperature in °C", "start") + word(x1, 20, vi ? "cách chảo, mm" : "way from the pan in mm", "end");
      out += line(x0, py(LIMIT), x1, py(LIMIT), GREY, 1.3, true) + word(x1, py(LIMIT) - 6, "43 °C", "end");
      for (i = 0; i <= 90; i++) { s = v.len * i / 90; p.push(f1(px(s)) + "," + f1(py(warm(s, v)))); }
      out += '<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.8;' + mix("stroke", HOT) + '"/>';
      xe = px(v.len); xr = px(v.len - m.room);
      if (xr > x0) out += '<rect x="' + x0 + '" y="242" width="' + f1(xr - x0) + '" height="16" style="stroke-width:1;' + pale(HOT, 45) + '"/>';
      if (m.room > 0) out += '<rect x="' + f1(xr) + '" y="242" width="' + f1(xe - xr) + '" height="16" style="stroke-width:1;' + pale(COOL, 45) + '"/>';
      out += '<rect x="22" y="234" width="28" height="32" style="stroke-width:1;' + pale(GREY, 60) + '"/>';
      return out + word(W / 2, H - 10, m.room <= 0 ? (vi ? "không chỗ nào đủ nguội" : "no part is cool enough for a hand") : (vi ? "phần xanh không nóng quá 43 °C" : "the green part is not above 43 °C"));
    }
  };
})());
