/* I3, chapter 3: one carbon monoxide of an octahedron with six, and the charge of the whole complex on a slider. See figure.yaml. */
chbFigure("slide-the-charge", (function () {
  var W = 480, H = 320, BLUE = "#1D4ED8", GREY = "#64748B";
  var BAND = { "-2": 1747, "-1": 1860, "0": 2000, "1": 2098, "2": 2204 }, METAL = { "-2": "Ti", "-1": "V", "0": "Cr", "1": "Mn", "2": "Fe" };
  var FULL = { "-2": 1, "-1": 0.76, "0": 0.52, "1": 0.3, "2": 0.12 }, FREE = 2143;
  function at(b) { return 40 + (2250 - b) / 550 * 400; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = BAND[v.charge];
      return { band: b, line: 1981.8 + 115.2 * v.charge, share: b * b / (FREE * FREE), say: v.charge < -1 ? "soft" : v.charge < 0 ? "minus" : v.charge === 0 ? "middle" : v.charge < 2 ? "plus" : "stiff" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", full = FULL[v.charge], y = 100, x0 = 120, x1 = 250 - 16 * full, x2 = x1 + 100 + 10 * full, k;
      function lobe(x, way, long, wide) {
        var a = way * Math.PI / 180, up = [], down = [], i, u, w, s;
        for (i = 0; i <= 24; i += 1) {
          s = Math.PI * i / 24; u = long * (1 - Math.cos(s)) / 2; w = wide / 2 * Math.sin(s) * (0.55 + 0.45 * u / long);
          up.push(t.f2(x + u * Math.cos(a) - w * Math.sin(a)) + " " + t.f2(y - u * Math.sin(a) - w * Math.cos(a)));
          down.unshift(t.f2(x + u * Math.cos(a) + w * Math.sin(a)) + " " + t.f2(y - u * Math.sin(a) + w * Math.cos(a)));
        }
        return '<path d="M' + up.concat(down).join("L") + 'Z" style="fill:' + BLUE + ";fill-opacity:" + t.f2(0.06 + 0.6 * full) + ";stroke:" + BLUE + ';stroke-width:1.5"/>';
      }
      function stick(a, b, w) { return '<line x1="' + t.f2(a) + '" y1="' + y + '" x2="' + t.f2(b) + '" y2="' + y + '" style="stroke:' + GREY + ";stroke-width:" + t.f2(w) + '"/>'; }
      function ball(x, r, fill, edge, s) {
        return '<circle cx="' + t.f2(x) + '" cy="' + y + '" r="' + r + '" style="fill:' + fill + ";stroke:" + edge + ';stroke-width:1.6"/><text x="' + t.f2(x) + '" y="' + (y + 5) +
          '" text-anchor="middle" style="font-size:14px;fill:#1F2328">' + s + "</text>";
      }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(lobe(x1, 105, 74, 38), lobe(x1, -105, 74, 38), lobe(x2, 75, 52, 27), lobe(x2, -75, 52, 27));
      out.push(stick(x0, x1, 2.5 + 7 * full), stick(x1, x2, 2.5 + 7 * (1 - full)), ball(x0, 24, "#CBD5E1", "#334155", METAL[v.charge]), ball(x1, 14, "#C3CBD5", GREY, "C"), ball(x2, 15, "#EFBFA8", "#C2410C", "O"));
      out.push(word(x0, 58, (v.charge > 0 ? "+" : v.charge < 0 ? "\u2212" : "") + Math.abs(v.charge)));
      out.push(word(t.f2((x1 + x2) / 2), 18, vi ? "đám mây có dấu sao" : "cloud with the star", "middle", "fill:" + BLUE));
      out.push('<line class="axis" x1="40" y1="272" x2="440" y2="272"/>');
      for (k = 2200; k >= 1700; k -= 100) out.push('<line class="axis" x1="' + t.f2(at(k)) + '" y1="272" x2="' + t.f2(at(k)) + '" y2="277"/>', word(t.f2(at(k)), 292, String(k)));
      out.push(word(240, 312, vi ? "số sóng, cm\u207b\u00b9" : "wavenumber, cm\u207b\u00b9"));
      out.push('<line x1="' + t.f2(at(FREE)) + '" y1="272" x2="' + t.f2(at(FREE)) + '" y2="222" style="stroke:' + GREY + ';stroke-width:2;stroke-dasharray:4 3"/>', word(t.f2(at(FREE)), 214, vi ? "CO tự do" : "free CO"));
      out.push('<line x1="' + t.f2(at(m.band)) + '" y1="272" x2="' + t.f2(at(m.band)) + '" y2="236" style="stroke:' + BLUE + ';stroke-width:6"/>');
      if (Math.abs(v.charge) < 3) out.push(word(t.f2(at(m.band) - (v.charge === 2 ? 14 : 0)), v.charge === 2 ? 256 : 228, String(m.band), v.charge === 2 ? "end" : "middle", "font-weight:700;fill:" + BLUE));
      return out.join("");
    },
  };
})());
