/* P9, chapter 2: the arrival time of one photon after the other, and the boxes that fill; see figure.yaml. The times are invented. */
chbFigure("one-photon-at-a-time", (function () {
  var W = 480, H = 340, X0 = 40, X1 = 464, Y0 = 296, BOX = 0.5, END = 15, UNIT = 4.4, SAY = ["flash", "wait", "stop", "mark"], HUE = { light: "#6D28D9", glow: "#1D4ED8", grey: "#6B7280", star: "#B45309" }, TIMES = [];
  (function () { var x = 20262767, k; for (k = 0; k < 200; k += 1) { x = (16807 * x) % 2147483647; TIMES.push(-3 * Math.log(x / 2147483647)); } })();
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function at(q) { return X0 + (X1 - X0) * q / END; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function arrow(x0, x1, y, hex) {
    return '<line x1="' + x0 + '" y1="' + y + '" x2="' + (x1 - 8) + '" y2="' + y + '" style="stroke-width:3;' + ink("stroke", hex) + '"/><polygon points="' + x1 + "," + y + " " + (x1 - 10) + "," + (y - 5) + " " + (x1 - 10) + "," + (y + 5) + '" style="' + ink("fill", hex) + '"/>';
  }
  function star(t, x, y, r) {
    var p = [], k, a, q;
    for (k = 0; k < 10; k += 1) { a = Math.PI / 2 + k * Math.PI / 5; q = k % 2 ? 0.42 * r : r; p.push(t.f2(x + q * Math.cos(a)) + "," + t.f2(y - q * Math.sin(a))); }
    return '<polygon points="' + p.join(" ") + '" style="' + ink("fill", HUE.star) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var step = Math.round(v.step), n = Math.round(v.photon), time = TIMES[n - 1], marks = step === 4 ? n : n - 1, sum = 0, k;
      for (k = 0; k < marks; k += 1) sum += TIMES[k];
      return { clock: step === 1 ? 0 : step === 2 ? time / 2 : time, marks: marks, mean: sum / marks, say: SAY[step - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", step = Math.round(v.step), n = Math.round(v.photon), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', high = [], k, b, y = 44, up = step === 2, a;
      if (step === 1) out += arrow(24, 122, y, HUE.light) + word(68, y - 14, vi ? "ch\u1edbp s\u00e1ng" : "flash", "middle", HUE.light);
      out += '<circle cx="144" cy="' + y + '" r="16" style="fill-opacity:0.3;stroke-width:1.6;' + ink("fill", up ? HUE.star : HUE.grey) + ";" + ink("stroke", up ? HUE.star : HUE.grey) + '"/>' + (up ? star(t, 144, y, 11) : "");
      if (step >= 3) out += arrow(166, 268, y, HUE.glow) + word(214, y - 14, "photon", "middle", HUE.glow);
      out += '<rect x="272" y="' + (y - 20) + '" width="22" height="40" rx="3" style="fill-opacity:0.3;stroke-width:1.6;' + ink("fill", HUE.grey) + ";" + ink("stroke", HUE.grey) + '"/>' + word(283, y + 38, vi ? "\u0111\u1ea7u d\u00f2" : "detector");
      a = 2 * Math.PI * m.clock / END;
      out += '<circle cx="384" cy="' + y + '" r="28" style="fill:none;stroke-width:2;' + ink("stroke", "#334155") + '"/><line x1="384" y1="' + y + '" x2="' + t.f2(384 + 22 * Math.sin(a)) + '" y2="' + t.f2(y - 22 * Math.cos(a)) +
        '" style="stroke-width:3;' + ink("stroke", "#334155") + '"/>' + word(384, y + 48, t.num(m.clock, 2) + " ns");
      for (k = 0; k < m.marks; k += 1) {
        b = Math.floor(TIMES[k] / BOX);
        high[b] = (high[b] || 0) + 1;
        var fresh = step === 4 && k === n - 1;
        out += '<rect x="' + t.f2(at(b * BOX) + 1) + '" y="' + t.f2(Y0 - UNIT * high[b] + 0.4) + '" width="' + t.f2(at(BOX) - X0 - 2) + '" height="' + (UNIT - 0.8).toFixed(1) + '" style="fill-opacity:' + (fresh ? 1 : 0.5) + ";stroke:none;" + ink("fill", fresh ? "#BE123C" : HUE.glow) + '"/>';
      }
      if (step === 4) { b = Math.floor(TIMES[n - 1] / BOX); a = at((b + 0.5) * BOX); y = Y0 - UNIT * high[b] - 4; out += '<polygon points="' + t.f2(a) + "," + t.f2(y) + " " + t.f2(a - 6) + "," + t.f2(y - 12) + " " + t.f2(a + 6) + "," + t.f2(y - 12) + '" style="' + ink("fill", "#BE123C") + '"/>'; }
      out += '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>';
      [0, 5, 10, 15].forEach(function (q) { out += '<text class="num" x="' + t.f2(at(q)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + q + "</text>"; });
      return out + word((X0 + X1) / 2, H - 9, vi ? "th\u1eddi gian ch\u1edd, ns" : "waiting time, ns");
    },
  };
})());
