/* B2, chapter 11: the voltage and the pH as one push; see figure.yaml. */
chbFigure("mix-the-two-parts", (function () {
  var W = 440, H = 330, BLUE = "#2563EB", ORANGE = "#D97706", QUIET = "#6B7280", BODY = "#475569", TOP = 78, LOW = 118;
  var T = 310.15, R = 8.314462618, F = 96485.33212, UNIT = 1000 * Math.LN10 * R * T / F;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function tint(hex, part) { return "fill:color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #fff))"; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '"' + (more ? ' style="' + more + '"' : "") + ">" + s + "</text>"; }
  function mark(x, y, plus, hex) {
    return '<path d="M' + (x - 4) + " " + y + "h8" + (plus ? "M" + x + " " + (y - 4) + "v8" : "") + '" style="fill:none;stroke-width:1.8;' + ink("stroke", hex) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var crowd = UNIT * (v.arrive - v.start), push = v.volt + crowd, say;
      if (Math.abs(push) < 0.5) say = "none";
      else if (push < 0) say = "back";
      else if (crowd < -0.01) say = "against";
      else say = v.volt >= crowd ? "volt" : "crowd";
      return { crowd: crowd, push: push, energy: F * push / 1e6, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, n, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      // the two waters: the lower the pH, the stronger the colour
      function water(y, h, ph) { return '<rect x="0" y="' + y + '" width="' + W + '" height="' + h + '" style="stroke:none;' + tint(ORANGE, Math.round(4 + 9 * (8.5 - ph))) + '"/>'; }
      out += water(0, TOP, v.start) + water(LOW, 74, v.arrive);
      out += '<rect x="0" y="' + TOP + '" width="' + W + '" height="' + (LOW - TOP) + '" style="stroke:none;' + tint(QUIET, 22) + '"/>';
      for (k = 0; k < 40; k++) [TOP, LOW].forEach(function (y) { out += '<circle cx="' + (5.5 + 11 * k) + '" cy="' + y + '" r="4.6" style="stroke:none;' + tint(QUIET, 55) + '"/>'; });
      // one pair of charges for each 10 mV
      n = Math.round(v.volt / 10);
      for (k = 0; k < n; k++) {
        var x = W / 2 + (k % 2 ? -1 : 1) * (38 + 19 * Math.floor(k / 2));
        out += mark(x, TOP - 14, true, ORANGE) + mark(x, LOW + 14, false, BLUE);
      }
      // the arrow: the way that the sum points
      if (m.say === "none") out += '<circle cx="' + W / 2 + '" cy="98" r="7" style="fill:none;stroke-width:3;' + ink("stroke", BODY) + '"/>';
      else {
        var d = m.push > 0 ? 1 : -1, w = 2 + Math.min(10, Math.abs(m.push) / 30), tip = 98 + 42 * d, neck = tip - (8 + w) * d;
        out += '<path d="M' + W / 2 + " " + (98 - 38 * d) + "V" + t.f2(neck) + '" style="fill:none;stroke-width:' + t.f2(w) + ";" + ink("stroke", ORANGE) + '"/>';
        out += '<path d="M' + W / 2 + " " + tip + "L" + t.f2(W / 2 - 5 - w) + " " + t.f2(neck) + "H" + t.f2(W / 2 + 5 + w) + 'Z" style="stroke:none;' + ink("fill", ORANGE) + '"/>';
      }
      out += text(10, 20, vi ? "nơi H⁺ xuất phát" : "where H⁺ starts", "start") + text(W - 10, 20, "pH " + v.start.toFixed(1).replace(".", vi ? "," : "."), "end");
      out += text(10, 184, vi ? "nơi H⁺ đến" : "where H⁺ arrives", "start") + text(W - 10, 184, "pH " + v.arrive.toFixed(1).replace(".", vi ? "," : "."), "end");
      // the bars
      var zero = 210, scale = 0.45;
      function at(u) { return zero + scale * u; }
      function bar(y, a, b, hex, name) {
        var l = Math.min(a, b), r = Math.max(a, b);
        return (r - l > 0.01 ? '<rect x="' + t.f2(at(l)) + '" y="' + y + '" width="' + t.f2(scale * (r - l)) + '" height="20" style="stroke-width:1.5;' + tint(hex, 45) + ";" + ink("stroke", hex) + '"/>' : "") + text(10, y + 15, name, "start");
      }
      out += bar(206, 0, v.volt, BLUE, vi ? "điện áp" : "voltage") + bar(232, v.volt, m.push, ORANGE, "pH") + bar(258, 0, m.push, BODY, vi ? "tổng" : "the sum");
      out += '<path d="M' + zero + ' 200V288M' + t.f2(at(v.volt)) + ' 206V252M' + t.f2(at(m.push)) + ' 232V278" style="fill:none;stroke-width:1;' + ink("stroke", BODY) + '"/>';
      out += '<path d="M' + at(-280) + " 288H" + at(460) + '" style="fill:none;stroke-width:1.2;' + ink("stroke", BODY) + '"/>';
      for (k = -200; k <= 400; k += 100) out += '<path d="M' + at(k) + ' 288v5" style="fill:none;stroke-width:1.2;' + ink("stroke", BODY) + '"/>' + text(at(k), 307, k < 0 ? "−" + -k : k);
      return out + text(10, 307, "mV", "start");
    }
  };
})());
