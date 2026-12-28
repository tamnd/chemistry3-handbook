/* E3, chapter 11: a map of water activity and pH with the corners of six bacteria, and a list of those that go on; see figure.yaml. */
chbFigure("map-of-food", (function () {
  var W = 460, H = 262, X0 = 40, X1 = 290, Y0 = 208, Y1 = 28, GREY = "#6B7280", INK = "#1F2328";
  // name, lowest water activity, lowest pH, lowest temperature, colour (data/E3/three-limits)
  var ALL = [["Staph. aureus", 0.83, 4, 7, "#B45309"], ["Listeria", 0.92, 4.4, -0.4, "#0369A1"], ["Cl. botulinum A", 0.935, 4.6, 10, "#B91C1C"],
    ["Salmonella", 0.94, 3.7, 5.2, "#15803D"], ["E. coli", 0.95, 4, 6.5, "#374151"], ["Campylobacter", 0.987, 4.9, 30, "#7C3AED"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function goes(b, v) { return v.aw >= b[1] - 1e-6 && v.ph >= b[2] - 1e-6 && v.temp >= b[3] - 1e-6; }
  function px(a) { return X0 + (X1 - X0) * (a - 0.8) / 0.2; }
  function py(p) { return Y0 - (Y0 - Y1) * (p - 2) / 6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = ALL.filter(function (b) { return goes(b, v); }).length;
      return { count: n, say: n ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 2; k <= 8; k += 1) out += line(k > 2 ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 10, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 4; k += 1) out += line("tick", px(0.8 + 0.05 * k), Y0, px(0.8 + 0.05 * k), Y0 + 4) + text("num", px(0.8 + 0.05 * k), Y0 + 18, t.num(0.8 + 0.05 * k, 2));
      ALL.forEach(function (b, i) {
        var on = goes(b, v), warm = v.temp >= b[3] - 1e-6, d = "M" + t.f2(px(b[1])) + " " + Y1 + "V" + t.f2(py(b[2])) + "H" + X1, y = 52 + 23 * i;
        out += '<path fill="' + b[4] + '" fill-opacity="' + (on ? 0.07 : 0) + '" stroke-width="' + (on ? 2 : 1.2) + '"' + (warm ? "" : ' stroke-dasharray="4 4"') + " " + ink("stroke", b[4]) + ' d="' + d + (on ? "V" + Y1 + "Z" : "") + '"/>';
        out += '<circle r="5" stroke-width="1.6" cx="312" cy="' + y + '" ' + (on ? ink("fill", b[4]) : 'fill="none" ' + ink("stroke", b[4])) + "/>";
        out += text("num", 324, y + 4, b[0], "start");
      });
      out += '<circle r="5.5" ' + ink("fill", INK) + ' cx="' + t.f2(px(v.aw)) + '" cy="' + t.f2(py(v.ph)) + '"/>';
      out += text("num", X0 - 14, 16, "pH", "start") + text("num", (X0 + X1) / 2, 246, vi ? "hoạt độ nước" : "water activity");
      out += text("num", 306, 30, vi ? "đặc: có thể mọc" : "filled: can grow", "start") + text("num", 306, 200, vi ? "nét đứt: quá lạnh" : "broken line: too cold", "start");
      return out;
    },
  };
})());
