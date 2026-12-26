/* O2, chapter 11: methyl orange between pH 0 and 7. The still twin is figs/O2/o2-11-dye-by-ph.py. The list is closed: only this dye. The hills have their
   measured places, 510 and 458 nm; their form is drawn for the eye. */
chbFigure("dye-by-ph", (function () {
  var W = 420, H = 214, PKA = 3.47, RED = "#D3342E", GOLD = "#A16207", GREEN = "#0F6868";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function hill(nm, top) { return Math.exp(-0.5 * Math.pow((nm - top) / 48, 2)); }
  function mix(share) {                                                // yellow, orange, red: a colour for the eye
    var stops = share < 0.5 ? [[242, 194, 48], [240, 138, 29], 2 * share] : [[240, 138, 29], [211, 52, 46], 2 * share - 1];
    return "rgb(" + [0, 1, 2].map(function (k) { return Math.round(stops[0][k] + stops[2] * (stops[1][k] - stops[0][k])); }).join(",") + ")";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.pow(10, v.ph - PKA);
      return { "with": 100 / (1 + x), without: 100 * x / (1 + x), say: v.ph < 3.05 ? "red" : v.ph > 4.45 ? "yellow" : "orange" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = t.f2, share = m["with"] / 100, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(x, y, s, hex, anchor, size) {
        out += '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '" ' +
          (hex ? ink("fill", hex).replace('style="', 'style="font-size:' + (size || 12) + "px;") : 'style="font-size:' + (size || 12) + 'px"') + ">" + s + "</text>";
      }
      // The scale of the pH, with the range where the colour changes.
      function at(ph) { return 40 + 48 * ph; }
      out += '<rect x="' + f(at(3.1)) + '" y="14" width="' + f(48 * 1.3) + '" height="12" fill="#F08A1D" fill-opacity="0.45"/><path class="axis" d="M' + at(0) + " 20H" + at(7);
      for (var k = 0; k < 8; k++) out += "M" + at(k) + " 20v5";
      out += '"/>';
      for (k = 0; k < 8; k++) text(at(k), 39, String(k), "", "middle", 11);
      out += '<circle cx="' + f(at(v.ph)) + '" cy="20" r="6" class="bg" stroke-width="2.4" ' + ink("stroke", GREEN) + "/>";
      text(22, 24, "pH");
      // The two hills and the sum.
      var x0 = 24, y0 = 178, step = 238 / 290;
      function across(nm) { return x0 + (nm - 380) * step; }
      function curve(high, stroke) {
        var d = "";
        for (var nm = 380; nm <= 670; nm += 5) d += (d ? "L" : "M") + f(across(nm)) + " " + f(y0 - high(nm));
        out += '<path d="' + d + '" fill="none" ' + stroke + "/>";
      }
      function acid(nm) { return 108 * share * hill(nm, 510); }
      function base(nm) { return 90 * (1 - share) * hill(nm, 458); }
      out += '<path class="axis" d="M' + x0 + " 54V" + y0 + "H" + (x0 + 246);
      [400, 500, 600].forEach(function (nm) { out += "M" + f(across(nm)) + " " + (y0 - 3) + "v6"; });
      out += '"/>';
      [400, 500, 600].forEach(function (nm) { text(across(nm), y0 + 15, String(nm), "", "middle", 11); });
      text(x0 + 122, 208, vi ? "bước sóng, nm" : "wavelength in nm");
      curve(function (nm) { return acid(nm) + base(nm); }, 'stroke="currentColor" stroke-width="2.4"');
      curve(acid, 'stroke-width="1.7" stroke-dasharray="6 4" ' + ink("stroke", RED));
      curve(base, 'stroke-width="1.7" ' + ink("stroke", GOLD));
      out += '<path d="M196 66h22" stroke-width="1.7" stroke-dasharray="6 4" ' + ink("stroke", RED) + '/><path d="M196 82h22" stroke-width="1.7" ' + ink("stroke", GOLD) + '/><path d="M196 98h22" stroke="currentColor" stroke-width="2.4"/>';
      text(223, 70, vi ? "có proton" : "with the proton", RED, "start");
      text(223, 86, vi ? "không có proton" : "without", GOLD, "start");
      text(223, 102, vi ? "cả hai cộng lại" : "both together", "", "start");
      // The glass.
      out += '<rect x="331" y="131" width="58" height="46" fill="' + mix(share) + '"/><path d="M326 108L330 112V178H390V112L394 108" fill="none" stroke="currentColor" stroke-width="1.8"/>';
      var word = m.say === "red" ? (vi ? "đỏ" : "red") : m.say === "yellow" ? (vi ? "vàng" : "yellow") : vi ? "da cam" : "orange";
      text(360, 198, word, "", "middle", 13);
      return out;
    },
  };
})());
