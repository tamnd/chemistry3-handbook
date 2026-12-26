/* A3, chapter 4: a grating that turns between two slits that stand still, and the colour that goes out; see figure.yaml. */
chbFigure("turn-the-grating", (function () {
  var W = 460, H = 270, PX = 370, PY = 122, LONG = 285, HALF = 15, SPACING = 1e6 / 1200, B0 = 30, B1 = 430, LOW = 160, HIGH = 820, VIOLET = "#7E22CE";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  /* About the colour of a wavelength in nm, darkened as in the printed figures. */
  function colour(nm) {
    var s = [[380, 0.45, 0, 0.75], [440, 0.2, 0.1, 0.95], [490, 0, 0.55, 0.8], [530, 0, 0.62, 0.15], [580, 0.8, 0.72, 0], [610, 0.92, 0.42, 0], [645, 0.82, 0.05, 0.05], [780, 0.55, 0, 0]], k = 1, a, b;
    nm = Math.max(380, Math.min(780, nm));
    while (nm > s[k][0]) k += 1;
    a = s[k - 1]; b = s[k];
    return "rgb(" + [1, 2, 3].map(function (i) { return Math.round(255 * (a[i] + (nm - a[0]) / (b[0] - a[0]) * (b[i] - a[i]))); }).join(",") + ")";
  }

  function way(degrees, r) { var a = degrees * Math.PI / 180; return [PX + r * Math.cos(a), PY - r * Math.sin(a)]; }
  function px(nm) { return B0 + (B1 - B0) * (nm - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nm = 2 * SPACING * Math.cos(HALF * Math.PI / 180) * Math.sin(v.turn * Math.PI / 180);
      return { colour: nm, guest: nm / 2, say: nm < 400 ? "below" : nm > 700 ? "above" : "seen" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', normal = 180 + v.turn, wide = ' stroke-width="3" stroke="currentColor"', k;
      function between(a, b, look) { return line("", a[0], a[1], b[0], b[1], look); }
      function shade(nm) { return nm >= 400 && nm <= 700 ? "stroke:" + colour(nm) : "stroke:#6B7280"; }
      [[180 + HALF, "stroke:#A16207"], [180 - HALF, shade(m.colour)]].forEach(function (one) {
        var end = way(one[0], LONG);
        out += between(way(one[0], 4), way(one[0], LONG + 22), ' stroke-width="2.6" style="' + one[1] + '"') + line("", end[0], end[1] - 26, end[0], end[1] - 4, wide) + line("", end[0], end[1] + 4, end[0], end[1] + 26, wide);
      });
      out += between(way(180, 0), way(180, 120), ' class="ref"') + between(way(normal, 0), way(normal, 120), ' stroke-dasharray="5 3" stroke-width="1.4" ' + ink("stroke", VIOLET));
      out += between(way(normal + 90, 46), way(normal - 90, 46), ' stroke-width="6" ' + ink("stroke", VIOLET));
      out += text("num", PX + 34, PY + 4, t.num(v.turn, 1) + "°", "start");
      out += text("num", 110, 28, vi ? "ra khỏi khe" : "goes out", "start") + text("num", 110, 216, vi ? "ánh sáng trắng đi vào" : "white light goes in", "start");
      for (k = 0; k < 60; k += 1) out += '<rect x="' + t.f2(px(400 + 5 * k)) + '" width="' + t.f2(px(405) - px(400) + 0.3) + '" y="240" height="9" style="fill:' + colour(402.5 + 5 * k) + '"/>';
      out += line("axis", B0, 249, B1, 249);
      for (k = 200; k <= 800; k += 100) out += line("tick", px(k), 249, px(k), 253) + text("num", px(k), 265, t.num(k, 0));
      [[m.colour, vi ? "ra" : "out"], [m.guest, vi ? "khách" : "guest"]].forEach(function (one) { out += line("line", px(one[0]), 237, px(one[0]), 249, ' style="stroke-width:3"') + text("num", px(one[0]), 233, one[1]); });
      return out + text("num", 452, 265, "nm", "end");
    },
  };
})());
