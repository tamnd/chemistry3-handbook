/* M2, chapter 7: a chain with the links 2.0 + d and 2.0 - d in eV, and its two bands, +- sqrt(b1^2 + b2^2 + 2 b1 b2 cos(2ka)).
   See figure.yaml. */
chbFigure("gap-opens", (function () {

  var W = 460, H = 262, FULL = "#111827", BAND = "#6D28D9", COPPER = "#B45309", BX = 74, BW = 200, MID = 160, UN = 19;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex)); }
  function high(a, b, q) { return Math.sqrt(Math.max(0, a * a + b * b + 2 * a * b * Math.cos(q))); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 2 + v.d, b = 2 - v.d, g = 2 * Math.abs(a - b);
      return { strong: a, weak: b, gap: g, say: v.d < 0.05 ? "none" : v.d < 0.95 ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, x, xs = [], up = [], down = [], h, e, a = 2 + v.d, b = 2 - v.d, half = m.gap / 2;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 8; i++) xs.push(48 + 52 * i + (i % 2 ? -7 : 7) * v.d);
      for (i = 0; i < 7; i++) out.push(bar(xs[i], 32, xs[i + 1], 32, FULL, 0.4 + 1.6 * (i % 2 ? b : a)));
      xs.forEach(function (p) { out.push('<circle r="12" ' + ink("fill", COPPER) + ' cx="' + t.f2(p) + '" cy="32"/>'); });
      if (half > 0.02) out.push('<rect x="' + BX + '" y="' + t.f2(MID - UN * half) + '" width="' + BW + '" height="' + t.f2(2 * UN * half) + '" fill="' + BAND + '" fill-opacity="0.13"/>');
      for (e = -4; e <= 4; e += 2) out.push(line("axis", BX - 4, MID - UN * e, BX, MID - UN * e), text("num", BX - 8, MID - UN * e + 4, t.num(e, 0), "end"));
      out.push(line("axis", BX, 244, BX, 74), line("axis", BX, 244, BX + BW + 12, 244));
      for (i = 0; i <= 80; i++) { x = t.f2(BX + BW * i / 80); h = UN * high(a, b, Math.PI * i / 80); up.push(x + "," + t.f2(MID - h)); down.push(x + "," + t.f2(MID + h)); }
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", BAND) + ' points="' + up.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="3" ' + ink("stroke", FULL) + ' points="' + down.join(" ") + '"/>');
      out.push(text("lab", BX + 6, 72, "eV", "start"), text("num", BX, 257, "0"), text("num", BX + BW, 257, "π/2a"), text("lab", BX + BW + 24, 249, '<tspan font-style="italic">k</tspan>', "start"));
      out.push(text("lab", 300, MID - 60, vi ? "vùng trống" : "empty band", "start"), text("lab", 300, MID + 68, vi ? "vùng đầy" : "filled band", "start"));
      out.push(text("lab", 300, MID + 4, half > 0.02 ? (vi ? "vùng cấm: " : "gap: ") + t.num(m.gap, 1) + " eV" : (vi ? "không có vùng cấm" : "no gap"), "start"));
      return out.join("");
    },
  };
})());
